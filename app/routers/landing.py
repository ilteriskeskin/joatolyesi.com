import csv
import io
import re
import secrets
from xml.sax.saxutils import escape

from fastapi import APIRouter, Depends, Query, Request, Response
from fastapi.responses import HTMLResponse, RedirectResponse, StreamingResponse
from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import settings
from app.db import get_db
from app.deps import csrf_protect, get_current_user
from app.i18n.strings import DEFAULT_LANG, SUPPORTED_LANGS, get_strings
from app.models import Post, User, Waitlist
from app.rate_limit import limiter
from app.render import render
from app.seed import WEEKS

router = APIRouter()

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
SOURCE_RE = re.compile(r"^[a-z]{2,10}$")
REF_RE = re.compile(r"^[a-f0-9]{6,12}$")


@router.get("/", response_class=HTMLResponse)
async def index(
    request: Request,
    src: str | None = Query(default=None),
    ref: str | None = Query(default=None),
    user: User | None = Depends(get_current_user),
):
    if user is not None:
        return RedirectResponse("/app", status_code=303)
    return render(
        request, "index.html", user=user,
        source=src if src and SOURCE_RE.match(src) else "",
        ref=ref if ref and REF_RE.match(ref) else "",
        program_weeks=[(en, tr) for en, tr, _ in WEEKS],
    )


@router.get("/robots.txt")
async def robots():
    return Response(
        f"User-agent: *\nAllow: /\nDisallow: /admin/\n\nSitemap: {settings.base_url}/sitemap.xml\n",
        media_type="text/plain",
    )


@router.get("/sitemap.xml")
async def sitemap(db: AsyncSession = Depends(get_db)):
    paths = ["/", "/privacy", "/terms"]
    if not settings.waitlist_only:
        from app.guide_content import GUIDE
        from app.models import Kata

        paths += ["/guide", "/blog", "/resources", "/tips", "/kata", "/programs/30-day-jo-suburi", "/programs/30-day-bokken-suburi", "/programs/30-day-karate-kihon", "/programs/30-day-taekwondo-kibon"] + [f"/guide/{d}" for d in GUIDE]
        # Tüm branşlar, karate/taekwondo dahil (İlteriş kararı 2026-11-04):
        # listede gizli olsalar da sayfaları yayında ve aranabilir olmalı
        slugs = (await db.execute(select(Kata.slug))).scalars().all()
        paths += [f"/kata/{slug}" for slug in slugs]
        posts = (await db.execute(select(Post.slug, Post.created_at, Post.updated_at))).all()
        lastmod = {f"/blog/{slug}": (updated or created).date().isoformat() for slug, created, updated in posts}
        paths += list(lastmod)
    else:
        lastmod = {}
    # Her sayfa TR (parametresiz) ve EN (?lang=en) olarak, karşılıklı hreflang ile listelenir;
    # base.html'deki canonical/hreflang ile aynı kural (EN URL'leri GSC'de ayrı sayfa olarak görünüyordu).
    def entry(loc: str, p: str) -> str:
        tr, en = escape(settings.base_url + p), escape(settings.base_url + p + "?lang=en")
        return (
            f"<url><loc>{loc}</loc>"
            + (f"<lastmod>{lastmod[p]}</lastmod>" if p in lastmod else "")
            + f'<xhtml:link rel="alternate" hreflang="tr" href="{tr}"/>'
            + f'<xhtml:link rel="alternate" hreflang="en" href="{en}"/>'
            + f'<xhtml:link rel="alternate" hreflang="x-default" href="{tr}"/>'
            + "</url>"
        )

    urls = "".join(
        entry(escape(settings.base_url + p), p) + entry(escape(settings.base_url + p + "?lang=en"), p)
        for p in paths
    )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'
        f"{urls}</urlset>"
    )
    return Response(xml, media_type="application/xml")


@router.get("/privacy", response_class=HTMLResponse)
async def privacy(request: Request, user: User | None = Depends(get_current_user)):
    return render(request, "privacy.html", user=user)


@router.get("/terms", response_class=HTMLResponse)
async def terms(request: Request, user: User | None = Depends(get_current_user)):
    return render(request, "terms.html", user=user)


@router.post("/waitlist", response_class=HTMLResponse, dependencies=[Depends(csrf_protect)])
@limiter.limit("5/minute")
async def join_waitlist(request: Request, db: AsyncSession = Depends(get_db)):
    form = await request.form()
    email = str(form.get("email", "")).strip().lower()
    lang = str(form.get("lang", DEFAULT_LANG))
    source = str(form.get("source", "")).strip().lower()
    ref = str(form.get("ref", "")).strip().lower()

    resolved_lang = lang if lang in SUPPORTED_LANGS else DEFAULT_LANG
    strings = get_strings(resolved_lang)

    if not EMAIL_RE.match(email):
        return HTMLResponse(
            f'<p class="form-message form-message--error">{strings["form_error_invalid"]}</p>',
            status_code=422,
        )

    clean_source = source if SOURCE_RE.match(source) else None
    referred_by = ref if REF_RE.match(ref) else None

    stmt = (
        pg_insert(Waitlist)
        .values(
            email=email, lang=resolved_lang, source=clean_source,
            referral_code=secrets.token_hex(5), referred_by=referred_by,
        )
        .on_conflict_do_nothing(index_elements=["email"])
    )
    result = await db.execute(stmt)
    await db.commit()

    row = (await db.execute(select(Waitlist).where(Waitlist.email == email))).scalar_one()
    position = (
        await db.execute(select(func.count()).select_from(Waitlist).where(Waitlist.created_at <= row.created_at))
    ).scalar_one()
    own_link = f"{settings.base_url}/?ref={row.referral_code}"

    # Çakışmada insert olmaz (rowcount 0) — kayıt zaten var, o mesajı göster
    message = strings["form_already"] if result.rowcount == 0 else strings["form_success"]

    return HTMLResponse(
        f'<p class="form-message form-message--success">{message}</p>'
        f'<p class="form-position">{strings["form_position"].format(n=position)}</p>'
        f'<p class="form-referral-label">{strings["form_referral_label"]}</p>'
        f'<input type="text" class="form-referral-input" readonly value="{own_link}" '
        f'onclick="this.select()" onfocus="this.select()">'
    )


@router.get("/admin/waitlist")
async def admin_waitlist(token: str = Query(...), db: AsyncSession = Depends(get_db)):
    if token != settings.admin_token:
        return Response(status_code=404)

    result = await db.execute(select(Waitlist).order_by(Waitlist.created_at.desc()))
    rows = result.scalars().all()

    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["email", "lang", "source", "referral_code", "referred_by", "created_at"])
    for row in rows:
        writer.writerow([row.email, row.lang, row.source or "", row.referral_code, row.referred_by or "", row.created_at.isoformat()])
    buffer.seek(0)

    return StreamingResponse(
        iter([buffer.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=waitlist.csv"},
    )
