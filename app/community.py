"""Topluluk kartları (dashboard): haftanın meydan okuması (B-29) ve takip akışı (B-30).

Migration yok: meydan okuma, pratik kaydındaki `kata_slug` üzerinden sayılır;
takip akışı mevcut Follow + PracticeLog tablolarını okur.
Dürüstlük kuralı: katılımcı sayısı yalnız gerçek (demo olmayan) kullanıcılar,
isim listesi yalnız açık profiller. Sahte katılım yok.
"""

import hashlib
from datetime import UTC, date, datetime, timedelta

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.constants import demo_user_clause, public_user_clause
from app.daily import FALLBACK_DISCIPLINE, load_kata_pool
from app.models import Follow, Kata, PracticeLog, User

CHALLENGE_GOAL_DAYS = 3  # "2 günde 1" seri kuralıyla uyumlu, ulaşılabilir hedef
CHALLENGE_NAMES_SHOWN = 5
FEED_DAYS = 7
FEED_LIMIT = 6


def week_start_of(today: date) -> date:
    return today - timedelta(days=today.weekday())  # pazartesi


def choose_challenge_kata(katas: list[Kata], discipline: str, week_start: date) -> Kata | None:
    """Saf seçim: aynı branşta herkes aynı hafta aynı tekniği görür (ortak hedef).
    Havuz: branşın temel teknikleri (yoksa tüm kayıtları), branş boşsa aikijo."""
    pool = [k for k in katas if k.discipline == discipline] or [
        k for k in katas if k.discipline == FALLBACK_DISCIPLINE
    ]
    if not pool:
        return None
    pool = [k for k in pool if k.kind == "teknik"] or pool
    pool = sorted(pool, key=lambda k: k.slug)
    digest = hashlib.sha256(f"{week_start.isoformat()}:{pool[0].discipline}".encode()).hexdigest()
    return pool[int(digest, 16) % len(pool)]


async def weekly_challenge(
    db: AsyncSession, user: User, today: date | None = None, katas: list[Kata] | None = None
) -> dict | None:
    today = today or datetime.now(UTC).date()
    week_start = week_start_of(today)
    if katas is None:
        katas = await load_kata_pool(db, user)
    kata = choose_challenge_kata(katas, user.discipline, week_start)
    if kata is None:
        return None

    this_week = (
        PracticeLog.kata_slug == kata.slug,
        PracticeLog.practiced_on >= week_start,
        PracticeLog.practiced_on <= today,
        PracticeLog.is_rest_day.is_(False),
    )
    my_days = set(
        (
            await db.execute(
                select(PracticeLog.practiced_on).where(PracticeLog.user_id == user.id, *this_week).distinct()
            )
        ).scalars()
    )
    participants = (
        await db.execute(
            select(func.count(func.distinct(PracticeLog.user_id)))
            .join(User, User.id == PracticeLog.user_id)
            .where(*this_week, ~demo_user_clause())
        )
    ).scalar_one()
    public_names = list(
        (
            await db.execute(
                select(User.username)
                .join(PracticeLog, PracticeLog.user_id == User.id)
                .where(*this_week, public_user_clause(), User.id != user.id)
                .group_by(User.username)
                .order_by(func.max(PracticeLog.created_at).desc())
                .limit(CHALLENGE_NAMES_SHOWN)
            )
        ).scalars()
    )
    done = min(len(my_days), CHALLENGE_GOAL_DAYS)
    return {
        "kata": kata,
        "goal": CHALLENGE_GOAL_DAYS,
        "done": done,
        "complete": done >= CHALLENGE_GOAL_DAYS,
        "logged_today": today in my_days,
        "days_left": 6 - today.weekday(),  # bugün hariç haftanın kalan günleri
        "participants": participants,
        "public_names": public_names,
    }


async def following_feed(db: AsyncSession, user: User, today: date | None = None) -> dict:
    """Takip edilen açık profillerin son 7 gündeki en son pratiği (kişi başına bir satır)."""
    today = today or datetime.now(UTC).date()
    follows = (
        await db.execute(select(func.count(Follow.id)).where(Follow.follower_id == user.id))
    ).scalar_one()
    if not follows:
        return {"follows": 0, "people": []}
    since = today - timedelta(days=FEED_DAYS - 1)
    latest = (
        select(
            PracticeLog.user_id,
            func.max(PracticeLog.practiced_on).label("last_day"),
            func.count(func.distinct(PracticeLog.practiced_on)).label("days"),
        )
        .where(PracticeLog.practiced_on >= since, PracticeLog.is_rest_day.is_(False))
        .group_by(PracticeLog.user_id)
        .subquery()
    )
    rows = (
        await db.execute(
            select(User, latest.c.last_day, latest.c.days)
            .join(Follow, Follow.followee_id == User.id)
            .join(latest, latest.c.user_id == User.id)
            .where(Follow.follower_id == user.id, public_user_clause())
            .order_by(latest.c.last_day.desc(), latest.c.days.desc())
            .limit(FEED_LIMIT)
        )
    ).all()
    items = [
        {"user": u, "days_ago": (today - last_day).days, "days": days}
        for u, last_day, days in rows
    ]
    return {"follows": follows, "people": items}
