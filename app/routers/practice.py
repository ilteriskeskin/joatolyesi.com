import json
import uuid
from datetime import UTC, date, datetime, timedelta

from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.analytics import practice_logged_params
from app.community import following_feed, weekly_challenge
from app.config import settings
from app.daily import choose_daily_kata, load_kata_pool
from app.tips_content import pick_daily_tip
from app.constants import SELECTABLE_DISCIPLINES
from app.db import get_db
from app.guide_content import get_guide
from app.deps import csrf_protect, is_pro, require_user, waitlist_gate
from app.models import Enrollment, Kata, PracticeLog, Program, ProgramDay, PushSubscription, User
from app.rate_limit import limiter
from app.badges import BELTS, compute_badges, compute_belts
from app.render import render
from app.stats import (
    FREEZES_PER_MONTH,
    REST_DAYS_PER_WEEK,
    build_heatmap,
    completed_new_day_today,
    compute_longest_streak,
    practice_stats,
    rest_days_used_this_week,
    streak_info,
    total_practice_days,
    weekly_summary,
)

router = APIRouter(dependencies=[Depends(waitlist_gate)])


async def _first_session_card(db: AsyncSession, user: User) -> dict | None:
    """Hiç PracticeLog satırı (dinlenme günü dahil) olmayan kullanıcıya tek
    tıklık ilk seans kartı. Önce branşın ilk temel tekniği (aiki-jo'da suburi 1,
    bokken'de ichi no suburi), teknik yoksa ilk kata; Pro açıksa yalnız ücretsizler. Branşta kata yoksa
    yalnız guide linki döner."""
    has_log = (
        await db.execute(select(select(PracticeLog.id).where(PracticeLog.user_id == user.id).exists()))
    ).scalar_one()
    if has_log:
        return None
    stmt = select(Kata).where(Kata.discipline == user.discipline)
    if settings.pro_enabled:
        stmt = stmt.where(Kata.is_free)
    # Yeni başlayana uzun bir kata yerine temel teknik (İlteriş kararı 2026-11-04)
    stmt = stmt.order_by((Kata.kind != "teknik"), Kata.sort_order, Kata.title_en).limit(1)
    kata = (await db.execute(stmt)).scalar_one_or_none()
    guide = get_guide(user.discipline)
    return {
        "kata": kata,
        "discipline": user.discipline,
        "has_guide": bool(guide and guide.get("program")),
    }


REMINDER_DISMISS_COOKIE = "rem_dismiss"
REMINDER_DISMISS_MAX_AGE = 60 * 60 * 24 * 30  # "Şimdi değil": 30 gün gizle


def _reminder_return(next_path: str) -> str:
    """Kart program gün sayfasından da gösterilir: yalnız /programs/ altı yerel yola dön."""
    if next_path.startswith("/programs/") and "//" not in next_path and "\\" not in next_path and ":" not in next_path:
        return next_path
    return "/app"


async def _show_reminder_card(db: AsyncSession, user: User, request: Request | None) -> bool:
    """Hatırlatma kartı: e-posta hatırlatması kapalı + push aboneliği yok + 30 günlük
    "şimdi değil" çerezi yok. Çerez/ayar kontrolleri sorgudan önce — çoğu istekte DB'ye gitmez."""
    if user.reminders_enabled or (request is not None and request.cookies.get(REMINDER_DISMISS_COOKIE)):
        return False
    has_push = (
        await db.execute(select(select(PushSubscription.id).where(PushSubscription.user_id == user.id).exists()))
    ).scalar_one()
    return not has_push


async def _has_practice_log(db: AsyncSession, user: User) -> bool:
    """En az bir gerçek pratik kaydı (dinlenme günü sayılmaz): push "yumuşak soru"
    kartı yalnız ilk kayıttan sonra gösterilir."""
    return (
        await db.execute(
            select(
                select(PracticeLog.id)
                .where(PracticeLog.user_id == user.id, PracticeLog.is_rest_day.is_(False))
                .exists()
            )
        )
    ).scalar_one()


async def dashboard_context(db: AsyncSession, user: User, request: Request | None = None) -> dict:
    sinfo = await streak_info(db, user.id)
    longest_streak = await compute_longest_streak(db, user.id)
    practice_days = await total_practice_days(db, user.id)
    stats = await practice_stats(db, user.id)
    belts = compute_belts(practice_days)
    badges = compute_badges(stats["total_sessions"])
    week = await weekly_summary(db, user.id)
    heatmap = await build_heatmap(db, user.id)
    rest_days_left = max(0, REST_DAYS_PER_WEEK - await rest_days_used_this_week(db, user.id))
    recent = await db.execute(
        select(PracticeLog)
        .where(PracticeLog.user_id == user.id)
        .order_by(PracticeLog.practiced_on.desc(), PracticeLog.created_at.desc())
        .limit(10)
    )
    referral_count = (
        await db.execute(select(func.count(User.id)).where(User.referred_by == user.referral_code))
    ).scalar_one()

    # Programlar Pro kapalıyken herkese açık, Pro açıkken yalnız Pro (require_program_access);
    # banner yalnız programa erişimi olana gösterilir
    enrollment = None
    current_day = None
    program_opens_tomorrow = False
    current_day_obj = None
    if not settings.pro_enabled or is_pro(user):
        enrollment_result = await db.execute(
            select(Enrollment)
            .options(selectinload(Enrollment.program), selectinload(Enrollment.completed_days))
            .where(Enrollment.user_id == user.id)
            .order_by(Enrollment.activated_at.desc())
            .limit(1)
        )
        enrollment = enrollment_result.scalar_one_or_none()
        if enrollment:
            current_day = min(len(enrollment.completed_days) + 1, enrollment.program.duration_days)
            current_day_obj = (
                await db.execute(
                    select(ProgramDay).where(
                        ProgramDay.program_id == enrollment.program_id, ProgramDay.day_number == current_day
                    )
                )
            ).scalar_one_or_none()
            program_opens_tomorrow = (
                len(enrollment.completed_days) < enrollment.program.duration_days
                and completed_new_day_today(enrollment.completed_days)
            )

    # Programa kayıtlı olmayana program kartı (kayıtlıda mevcut banner kalır)
    program_card = None
    if enrollment is None and (not settings.pro_enabled or is_pro(user)):
        # programs.py bu modülü import ettiği için eşleme tembel alınır (tek kaynak: PROGRAM_DISCIPLINE)
        from app.routers.programs import PROGRAM_DISCIPLINE

        slug = next((s for s, d in PROGRAM_DISCIPLINE.items() if d == user.discipline), None)
        if slug:
            program_card = (
                await db.execute(select(Program).where(Program.slug == slug, Program.is_published))
            ).scalar_one_or_none()

    first_session_card = await _first_session_card(db, user)
    # aikijo + pratiği yok + kayıtsız: ilk seans kartı programın 1. günü olur (tek kart);
    # ayrı program kartı ve "başlangıç programı" linki gösterilmez
    fs_program = bool(
        first_session_card
        and program_card
        and first_session_card["discipline"] == "aikijo"
        and first_session_card["kata"] is not None
        and first_session_card["kata"].slug == "choku-tsuki"
    )

    today = datetime.now(UTC).date()
    kata_pool = await load_kata_pool(db, user)
    return {
        "challenge": await weekly_challenge(db, user, today, katas=kata_pool),
        "feed": await following_feed(db, user, today),
        "first_session_card": first_session_card,
        "show_push_prompt": await _has_practice_log(db, user),
        "show_reminder_card": await _show_reminder_card(db, user, request),
        "daily_kata": choose_daily_kata(kata_pool, user, today),
        "daily_tip": pick_daily_tip(today),
        "streak_last_day": sinfo["last_day"],
        "streak_last_day_freeze": sinfo["last_day_freeze"],
        "streak": sinfo["streak"],
        "longest_streak": max(longest_streak, sinfo["streak"]),
        "freezes_left": sinfo["freezes_left"],
        "freezes_total": FREEZES_PER_MONTH,
        "rest_days_left": rest_days_left,
        "rest_days_total": REST_DAYS_PER_WEEK,
        "practice_days": practice_days,
        "belts": belts,
        "badges": badges,
        "week": week,
        "heatmap": heatmap,
        "recent_logs": list(recent.scalars().all()),
        "enrollment": enrollment,
        "current_day": current_day,
        "program_opens_tomorrow": program_opens_tomorrow,
        "current_day_obj": current_day_obj,
        "program_card": program_card,
        "fs_program": fs_program,
        "today": datetime.now(UTC).date().isoformat(),
        "today_max": (datetime.now(UTC).date() + timedelta(days=1)).isoformat(),
        "disciplines": SELECTABLE_DISCIPLINES,
        "referral_link": f"{settings.base_url}/?ref={user.referral_code}",
        "referral_count": referral_count,
    }


@router.get("/app", response_class=HTMLResponse)
async def dashboard(request: Request, user: User = Depends(require_user), db: AsyncSession = Depends(get_db)):
    ctx = await dashboard_context(db, user, request)
    return render(request, "dashboard.html", user=user, **ctx)


@router.post("/app/practice", response_class=HTMLResponse, dependencies=[Depends(csrf_protect)])
@limiter.limit("30/minute")
async def log_practice(
    request: Request,
    practiced_on: date = Form(...),
    discipline: str = Form(...),
    minutes: int = Form(...),
    notes: str = Form(""),
    user: User = Depends(require_user),
    db: AsyncSession = Depends(get_db),
):
    # UTC+14'e kadar dilimlerde kullanıcının "bugün"ü sunucu UTC'sinden bir gün
    # ileride olabilir; o yüzden bir gün tolerans tanınır
    max_date = datetime.now(UTC).date() + timedelta(days=1)
    if discipline not in SELECTABLE_DISCIPLINES or minutes < 1 or minutes > 600 or practiced_on > max_date:
        ctx = await dashboard_context(db, user, request)
        return render(request, "_practice_panel.html", user=user, **ctx)

    db.add(
        PracticeLog(
            user_id=user.id,
            practiced_on=practiced_on,
            discipline=discipline,
            minutes=minutes,
            notes=notes.strip()[:2000] or None,
        )
    )
    await db.commit()
    ctx = await dashboard_context(db, user, request)
    # Bu kayıt tam bir kuşak eşiğine denk geldiyse kutlama/paylaşım anı göster
    # (sadece bu POST cevabında — sayfayı tekrar açınca bir daha çıkmaz)
    milestone_belt = next((belt_id for belt_id, n in BELTS if n > 0 and n == ctx["practice_days"]), None)
    response = render(request, "_practice_panel.html", user=user, milestone=milestone_belt, **ctx)
    # GA4 practice_logged: HTMX bu başlığı olay olarak tetikler, analytics.js gönderir
    params = practice_logged_params(discipline, minutes, "dashboard")
    if params:
        response.headers["HX-Trigger"] = json.dumps({"joryu:practice-logged": params})
    return response


@router.post("/app/rest-day", response_class=HTMLResponse, dependencies=[Depends(csrf_protect)])
@limiter.limit("30/minute")
async def log_rest_day(
    request: Request,
    practiced_on: date = Form(...),
    user: User = Depends(require_user),
    db: AsyncSession = Depends(get_db),
):
    """Planlı dinlenme günü işaretle: haftalık kota içindeyse ve o günde
    zaten kayıt yoksa seriyi bozmayan bir gün ekler."""
    today = datetime.now(UTC).date()
    max_date = today + timedelta(days=1)
    min_date = today - timedelta(days=today.weekday())  # bu haftanın pazartesisi
    already_used = await rest_days_used_this_week(db, user.id)
    existing = await db.execute(
        select(PracticeLog.id).where(PracticeLog.user_id == user.id, PracticeLog.practiced_on == practiced_on)
    )
    can_add = (
        min_date <= practiced_on <= max_date
        and already_used < REST_DAYS_PER_WEEK
        and existing.scalar_one_or_none() is None
    )
    if can_add:
        db.add(
            PracticeLog(
                user_id=user.id,
                practiced_on=practiced_on,
                is_rest_day=True,
            )
        )
        await db.commit()
    ctx = await dashboard_context(db, user, request)
    return render(request, "_practice_panel.html", user=user, **ctx)


@router.post("/app/reminders/enable", dependencies=[Depends(csrf_protect)])
@limiter.limit("30/minute")
async def enable_reminders(
    request: Request,
    next: str = Form(""),
    user: User = Depends(require_user),
    db: AsyncSession = Depends(get_db),
):
    """Dashboard kartındaki [Aç]: kullanıcının kendi tıklaması = rıza."""
    if not user.reminders_enabled:
        user.reminders_enabled = True
        await db.commit()
    return RedirectResponse(_reminder_return(next), status_code=303)


@router.post("/app/reminders/dismiss", dependencies=[Depends(csrf_protect)])
@limiter.limit("30/minute")
async def dismiss_reminders(request: Request, next: str = Form(""), user: User = Depends(require_user)):
    """[Şimdi değil]: kartı 30 gün gizler (çerez; sunucuda durum tutulmaz)."""
    response = RedirectResponse(_reminder_return(next), status_code=303)
    response.set_cookie(
        REMINDER_DISMISS_COOKIE, "1", max_age=REMINDER_DISMISS_MAX_AGE, httponly=True, samesite="lax",
        secure=settings.env == "production",
    )
    return response
