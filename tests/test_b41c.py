"""B-41c: taekwondo 30 gün programı (30-day-taekwondo-kibon) + B-43a(a) karate rehberi özeti."""

from sqlalchemy import select

from tests.test_b27 import client, db_user, get_csrf, signup  # noqa: F401

TKD = "30-day-taekwondo-kibon"


async def seeded():
    from app.seed import seed_content

    await seed_content()


async def test_taekwondo_program_seed_idempotent_and_complete(client):
    from app.db import async_session
    from app.models import Program, ProgramDay

    await seeded()
    await seeded()
    async with async_session() as db:
        progs = (await db.execute(select(Program).where(Program.slug == TKD))).scalars().all()
        assert len(progs) == 1  # çift satır yok
        days = (
            await db.execute(select(ProgramDay).where(ProgramDay.program_id == progs[0].id).order_by(ProgramDay.day_number))
        ).scalars().all()
    assert "Bir ay boyunca her gün yapılandırılmış taekwondo temel çalışması" in progs[0].description_tr
    assert "One month of daily, structured taekwondo basics" in progs[0].description_en
    assert [d.day_number for d in days] == list(range(1, 31))
    assert days[0].title_tr.startswith("Odak: Hazır duruşu (naranhi seogi, kibon junbi)")
    for n in (7, 14, 21, 28):
        assert "Bugün tekrar günü" in days[n - 1].content_tr and days[n - 1].title_tr.startswith("Tekrar günü")
    assert days[28].content_tr.startswith("Hafta teması: Birleştirme: temel ve poomsae.")
    assert "Her hareket için en az 10 tekrar önerilir (tekmelerde her bacak için)" in days[1].content_tr
    assert "Öneri: bölümü baştan sona en az 10 kez" in days[23].content_tr
    assert "Öneri: poomsae'yi baştan sona en az 10 kez" in days[25].content_tr
    for i in (1, 15, 21, 29):  # güvenlik + hoca cümlesi iki dilde
        d = days[i]
        assert "Duruşları ve tekmeleri zorlama" in d.content_tr and "hocana danış" in d.content_tr
        assert "Yanında hocan varsa" in d.content_tr
        assert "stop and ask your teacher" in d.content_en and "follow their line" in d.content_en
    # sıralama ilkesi: Taegeuk yalnız 22. günden sonra; partnerli çalışma yok
    assert not any("Taegeuk" in d.title_tr for d in days[:21])
    assert all("Taegeuk" in d.title_tr for d in days[21:27])
    text = " ".join(d.content_tr.lower() + d.content_en.lower() for d in days)
    assert "kyorugi" not in text and "hosinsul" not in text
    assert "ap kubi" not in text and "ap gubi" in text
    assert all(len(d.title_tr) <= 120 and len(d.title_en) <= 120 for d in days)
    # taşma riski: uzun boşluksuz kelime yok
    assert all(len(w) <= 40 for d in days for w in (d.title_tr + " " + d.content_tr).split())


async def test_taekwondo_program_visible_and_startable(client):
    from app.db import async_session
    from app.models import PracticeLog

    await seeded()
    r = await client.get("/programs")
    assert f"/programs/{TKD}" in r.text and "30 Günlük Taekwondo Başlangıç Programı" in r.text
    assert f"/programs/{TKD}" in (await client.get("/guide/taekwondo")).text
    assert f"/programs/{TKD}" in (await client.get("/sitemap.xml")).text
    detail = await client.get(f"/programs/{TKD}")
    assert detail.status_code == 200 and "taekwondo temeline" in detail.text and "jo'ya sıfırdan" not in detail.text

    email = await signup(client)
    csrf = await get_csrf(client, f"/programs/{TKD}")
    r = await client.post(f"/programs/{TKD}/enroll", data={"csrf_token": csrf})
    assert r.status_code == 303 and r.headers["location"] == f"/programs/{TKD}/day/1"
    assert "naranhi seogi" in (await client.get(f"/programs/{TKD}/day/1")).text
    csrf = await get_csrf(client, f"/programs/{TKD}/day/1")
    r = await client.post(f"/programs/{TKD}/day/1/complete", data={"csrf_token": csrf})
    assert r.status_code == 303
    user = await db_user(email)
    async with async_session() as db:
        logs = (await db.execute(select(PracticeLog).where(PracticeLog.user_id == user.id))).scalars().all()
    assert len(logs) == 1 and logs[0].discipline == "taekwondo" and logs[0].kata_slug is None


def test_karate_guide_summary_matches_verified_doc():
    from app.guide_content import PROGRAMS

    p = PROGRAMS["karate"]
    assert len(p["tr"]) == 4 and len(p["en"]) == 4
    joined = " ".join(p["tr"] + p["en"])
    assert "1 dk hedef" not in joined and "1-4. hafta" not in joined and "Weeks 1-4" not in joined
    assert p["tr"][0].startswith("1. hafta (1-7. gün): duruşlar ve ilk teknikler")
    assert p["en"][3].endswith("if you have a teacher, follow their order")
    assert "hocana danış" in p["tr"][3] and "ask your teacher" in p["en"][3]
