"""B-43b: dashboard program kartı kullanıcının branşına göre seçilir."""

import pytest
from sqlalchemy import select

from tests.test_b27 import client, db_user, get_csrf, signup  # noqa: F401

SLUGS = {
    "aikijo": "30-day-jo-suburi",
    "bokken": "30-day-bokken-suburi",
    "karate": "30-day-karate-kihon",
    "taekwondo": "30-day-taekwondo-kibon",
}


async def seeded():
    from app.seed import seed_content

    await seed_content()


def card_slugs(html):
    return {s for s in SLUGS.values() if f'href="/programs/{s}"' in html}


def test_mapping_is_inverse_of_program_discipline():
    from app.routers.programs import PROGRAM_DISCIPLINE

    assert {d: s for s, d in PROGRAM_DISCIPLINE.items()} == SLUGS


@pytest.mark.parametrize("disc", ["bokken", "karate", "taekwondo"])
async def test_card_has_branch_program_slug(client, disc):
    await seeded()
    await signup(client, discipline=disc)
    html = (await client.get("/app")).text
    assert card_slugs(html) == {SLUGS[disc]}
    assert html.count('class="card program-card') == 1


async def test_aikijo_fs_program_and_card_unchanged(client):
    await seeded()
    await signup(client)  # aikijo, pratiği yok: ilk seans = programın 1. günü (tek kart)
    html = (await client.get("/app")).text
    assert "first-session-card" in html
    assert f'action="/programs/{SLUGS["aikijo"]}/enroll"' in html
    assert 'class="card program-card' not in html


async def test_aikijo_with_practice_gets_program_card(client):
    from tests.test_b27 import add_logs

    await seeded()
    email = await signup(client)
    await add_logs((await db_user(email)).id, [0])
    html = (await client.get("/app")).text
    assert "first-session-card" not in html
    assert card_slugs(html) == {SLUGS["aikijo"]}


async def test_enrolled_user_gets_banner_not_card(client):
    await seeded()
    await signup(client, discipline="karate")
    slug = SLUGS["karate"]
    csrf = await get_csrf(client, f"/programs/{slug}")
    r = await client.post(f"/programs/{slug}/enroll", data={"csrf_token": csrf})
    assert r.status_code == 303
    html = (await client.get("/app")).text
    assert "program-banner" in html and f"/programs/{slug}/day/1" in html
    assert 'class="card program-card' not in html


async def test_discipline_without_program_has_no_card(client):
    from app.db import async_session

    await seeded()
    email = await signup(client)
    async with async_session() as db:
        user = await db_user(email)
        u = await db.get(type(user), user.id)
        u.discipline = "kendo"
        await db.commit()
    html = (await client.get("/app")).text
    assert 'class="card program-card' not in html
    assert not card_slugs(html)


async def test_unpublished_program_no_card(client):
    from app.db import async_session
    from app.models import Program

    await seeded()
    await signup(client, discipline="bokken")
    async with async_session() as db:
        p = (await db.execute(select(Program).where(Program.slug == SLUGS["bokken"]))).scalar_one()
        p.is_published = False
        await db.commit()
    try:
        html = (await client.get("/app")).text
        assert 'class="card program-card' not in html
    finally:
        async with async_session() as db:
            p = (await db.execute(select(Program).where(Program.slug == SLUGS["bokken"]))).scalar_one()
            p.is_published = True
            await db.commit()
