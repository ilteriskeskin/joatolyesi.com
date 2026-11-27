"""B-41b: karate 30 gün programı (30-day-karate-kihon)."""

from sqlalchemy import select

from tests.test_b27 import client, db_user, get_csrf, signup  # noqa: F401

KARATE = "30-day-karate-kihon"


async def seeded():
    from app.seed import seed_content

    await seed_content()


async def test_karate_program_seed_idempotent_and_complete(client):
    from app.db import async_session
    from app.models import Program, ProgramDay

    await seeded()
    await seeded()
    async with async_session() as db:
        progs = (await db.execute(select(Program).where(Program.slug == KARATE))).scalars().all()
        assert len(progs) == 1  # çift satır yok
        days = (
            await db.execute(select(ProgramDay).where(ProgramDay.program_id == progs[0].id).order_by(ProgramDay.day_number))
        ).scalars().all()
    assert "Bir ay boyunca her gün yapılandırılmış karate kihon" in progs[0].description_tr
    assert "One month of daily, structured karate kihon" in progs[0].description_en
    assert [d.day_number for d in days] == list(range(1, 31))
    assert days[0].title_tr == "Odak: Zenkutsu dachi: duruşu kur, yavaş ağırlık aktarımı"
    assert days[6].title_tr == "Tekrar günü (hafta 1)" and "Bugün tekrar günü" in days[6].content_tr
    assert days[28].content_tr.startswith("Hafta teması: Birleştirme: kihon ve kata.")
    assert "Öneri: bölümü baştan sona en az 10 kez" in days[23].content_tr
    assert "Öneri: katayı baştan sona en az 10 kez" in days[25].content_tr
    assert "Öneri: her hareket için en az 10 tekrar" in days[1].content_tr
    assert "Duruşları zorlama" in days[1].content_tr and "hocana danış" in days[1].content_tr
    # sıralama ilkesi: Taikyoku Shodan yalnız 22. günden sonra; kumite yok
    assert not any("Taikyoku" in d.title_tr for d in days[:21])
    assert all("Taikyoku" in d.title_tr for d in days[21:27])
    assert "kumite" not in " ".join(d.content_tr.lower() + d.content_en.lower() for d in days)
    assert all(len(d.title_tr) <= 120 and len(d.title_en) <= 120 for d in days)


async def test_karate_program_visible_and_startable(client):
    from app.db import async_session
    from app.models import PracticeLog

    await seeded()
    r = await client.get("/programs")
    assert f"/programs/{KARATE}" in r.text and "30 Günlük Karate Kihon Programı" in r.text
    assert f"/programs/{KARATE}" in (await client.get("/guide/karate")).text
    assert f"/programs/{KARATE}" in (await client.get("/sitemap.xml")).text
    detail = await client.get(f"/programs/{KARATE}")
    assert detail.status_code == 200 and "karate kihon" in detail.text and "jo'ya sıfırdan" not in detail.text

    email = await signup(client)
    csrf = await get_csrf(client, f"/programs/{KARATE}")
    r = await client.post(f"/programs/{KARATE}/enroll", data={"csrf_token": csrf})
    assert r.status_code == 303 and r.headers["location"] == f"/programs/{KARATE}/day/1"
    assert "Zenkutsu dachi" in (await client.get(f"/programs/{KARATE}/day/1")).text
    csrf = await get_csrf(client, f"/programs/{KARATE}/day/1")
    r = await client.post(f"/programs/{KARATE}/day/1/complete", data={"csrf_token": csrf})
    assert r.status_code == 303
    user = await db_user(email)
    async with async_session() as db:
        logs = (await db.execute(select(PracticeLog).where(PracticeLog.user_id == user.id))).scalars().all()
    assert len(logs) == 1 and logs[0].discipline == "karate" and logs[0].kata_slug is None
