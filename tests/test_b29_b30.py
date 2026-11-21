"""B-29 haftanın meydan okuması, B-30 takip akışı, EN canonical/hreflang + sitemap alternatifleri."""

import re
import uuid
from datetime import UTC, date, datetime
from types import SimpleNamespace

import httpx
import pytest
from sqlalchemy import select, update

pytestmark = pytest.mark.asyncio


@pytest.fixture()
async def client(migrated_db):
    from app.main import app
    from app.seed import seed_content

    await seed_content()
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as c:
        yield c


def unique(prefix):
    return f"{prefix}{uuid.uuid4().hex[:8]}"


async def csrf(client, path):
    r = await client.get(path)
    return re.search(r'name="csrf_token" value="([^"]+)"', r.text).group(1)


async def signup(client, public=False):
    from app.db import async_session
    from app.models import User

    email, username = f"{unique('c')}@test.com", unique("c")
    client.cookies.clear()
    token = await csrf(client, "/register")
    r = await client.post("/register", data={
        "email": email, "password": "password123", "username": username,
        "discipline": "aikijo", "csrf_token": token,
    })
    assert r.status_code == 303
    async with async_session() as db:
        if public:
            await db.execute(update(User).where(User.email == email).values(is_public=True))
            await db.commit()
        user = (await db.execute(select(User).where(User.email == email))).scalar_one()
    return user




async def log_kata(user_id, slug, on=None):
    from app.db import async_session
    from app.models import PracticeLog

    async with async_session() as db:
        db.add(PracticeLog(user_id=user_id, practiced_on=on or datetime.now(UTC).date(),
                           discipline="aikijo", minutes=10, kata_slug=slug))
        await db.commit()


def test_challenge_pick_is_shared_and_prefers_techniques():
    from app.community import choose_challenge_kata

    katas = [
        SimpleNamespace(slug=f"t{i}", discipline="aikijo", kind="teknik") for i in range(6)
    ] + [SimpleNamespace(slug="k1", discipline="aikijo", kind="kata")]
    monday = date(2026, 11, 16)
    first = choose_challenge_kata(katas, "aikijo", monday)
    assert first is choose_challenge_kata(list(reversed(katas)), "aikijo", monday)  # sıra bağımsız
    assert first.kind == "teknik"
    picks = {choose_challenge_kata(katas, "aikijo", date.fromordinal(monday.toordinal() + 7 * w)).slug for w in range(12)}
    assert len(picks) > 1  # haftadan haftaya değişir
    # branşta kayıt yoksa aikijo yedeği
    assert choose_challenge_kata(katas, "kendo", monday) is first


async def test_challenge_card_log_and_progress(client):
    from app.community import weekly_challenge
    from app.db import async_session

    user = await signup(client)
    r = await client.get("/app")
    assert 'id="challenge"' in r.text and "0/3" in r.text
    async with async_session() as db:
        slug = (await weekly_challenge(db, user))["kata"].slug
    token = await csrf(client, "/app")
    r = await client.post(f"/kata/{slug}/log", data={"csrf_token": token, "source": "challenge", "minutes": 10})
    assert r.status_code == 303 and r.headers["location"] == "/app?logged=1#challenge"
    r = await client.get("/app")
    assert "1/3" in r.text
    assert 'name="source" value="challenge"' not in r.text  # bugün tamam: düğme yok


async def test_challenge_participants_real_only(client):
    from app.community import weekly_challenge
    from app.db import async_session

    other = await signup(client, public=True)
    hidden = await signup(client)  # açık profil değil: sayılır ama adı görünmez
    viewer = await signup(client)
    async with async_session() as db:
        slug = (await weekly_challenge(db, viewer))["kata"].slug
    await log_kata(other.id, slug)
    await log_kata(hidden.id, slug)
    async with async_session() as db:
        c = await weekly_challenge(db, viewer)
    assert c["participants"] >= 2
    assert other.username in c["public_names"] and hidden.username not in c["public_names"]


async def test_following_feed(client):
    followee = await signup(client, public=True)
    viewer = await signup(client)
    r = await client.get("/app")
    assert "/practitioners" in r.text  # takip yokken keşfet bağlantısı
    token = await csrf(client, f"/u/{followee.username}")
    r = await client.post(f"/u/{followee.username}/follow", data={"csrf_token": token})
    assert r.status_code in (200, 303)
    await log_kata(followee.id, None)
    r = await client.get("/app")
    assert f'href="/u/{followee.username}"' in r.text


async def test_en_canonical_and_hreflang(client):
    r = await client.get("/guide?lang=en")
    assert '<link rel="canonical" href="https://joatolyesi.com/guide?lang=en">' in r.text
    assert '<link rel="alternate" hreflang="tr" href="https://joatolyesi.com/guide">' in r.text
    r = await client.get("/guide?lang=tr")
    assert '<link rel="canonical" href="https://joatolyesi.com/guide">' in r.text


async def test_sitemap_lists_en_alternates(client):
    r = await client.get("/sitemap.xml")
    assert 'xmlns:xhtml="http://www.w3.org/1999/xhtml"' in r.text
    assert "<loc>https://joatolyesi.com/guide?lang=en</loc>" in r.text
    assert 'hreflang="en" href="https://joatolyesi.com/guide?lang=en"' in r.text


def test_b37_second_batch_content_complete():
    """B-37 ikinci parti: onaylı 5 sayfa TR+EN dolu, ilgili slug'lar katalogda var."""
    from app.kata_content import CONTENT
    from app.seed import KARATE

    karate_slugs = {k["slug"] for k in KARATE}
    for slug in ("karate-gyaku-tsuki", "karate-shuto-uchi", "karate-heian-sandan",
                 "karate-tekki-shodan", "karate-jion"):
        for lang in ("tr", "en"):
            page = CONTENT[slug][lang]
            assert page["title"] and page["nedir"] and page["adimlar"] and page["sik_hatalar"]
            assert len(page["meta"]) <= 160
            assert "[^" not in str(page) and "`" not in str(page)
        assert set(CONTENT[slug]["tr"]["ilgili"]) <= karate_slugs, slug
