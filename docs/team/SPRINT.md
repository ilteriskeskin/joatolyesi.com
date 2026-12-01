# Aktif Sprint — 2026-12-01

Dal: `team/sprint-2026-12-01` (`main`'den; önceki sprint dalları merge edildi). Push, deploy ve prod erişimi yok, `.env` okunmaz.
Plan: product-owner seçti, orkestratör dosyaya yazdı. Yeni içerik yazılmaz; yalnız `docs/team/content/verified/` kullanılır.

## İş 1 — B-41c seed + görünürlük (developer → qa-reviewer)
Hipotez: Taekwondo rehberinden programa geçiş GSC talebini kayda dönüştürür. Ölçüt: deploy sonrası 2 haftada taekwondo `program_enroll`.

Kabul kriterleri:
- `app/seed.py`: `30-day-taekwondo-kibon` slug'ı, 30 gün; karate (B-41b) kalıbıyla aynı yapı; metin onaylı belgeyle birebir; seed idempotent; migration yok.
- `app/routers/programs.py`: slug, `PROGRAM_DISCIPLINE` girişi, karate'deki şablon bayrağının eşi.
- `/programs` dizininde görünür; sitemap'e eklenir (`app/routers/landing.py`).
- `app/templates/guide_discipline.html`: taekwondo rehberine program linki; çeviri anahtarı TR + EN.
- Enroll ve gün tamamlama çalışır, `PracticeLog` yazılır.
- `tests/test_b41c.py` (`tests/test_b41b.py`'den uyarlama): 30 gün, tekrar günleri 7/14/21/28, "en az 10 tekrar" + güvenlik/hoca cümlesi, link + sitemap, enroll 303. `pytest` yeşil.
- 375px'te program ve gün sayfası taşmaz.

## İş 2 — B-43a(a) karate özet metni (developer, küçük)
- `app/guide_content.py` `PROGRAMS["karate"]` TR ve EN metni `docs/team/content/verified/2026-11-29-b43a-karate-rehberi-program-ozeti.md` ile birebir. Eski "1 dk hedef" ve "1-4. hafta Taikyoku" ifadeleri kalkar.

## Kapsam dışı
B-43b (dashboard branş kartı) sonraki sprint. `PROGRAMS["taekwondo"]` özeti ve B-44 önce fact-checker'dan geçmeli. Belgede olmayan EN metin uydurulmaz.

## Kaynaklar
- `docs/team/content/verified/2026-11-30-30-gun-taekwondo-programi.md`
- `docs/team/content/verified/2026-11-29-b43a-karate-rehberi-program-ozeti.md`
- `app/seed.py` (~935-1140), `app/routers/programs.py` (~37-41, ~210), `app/routers/landing.py:61`, `app/templates/guide_discipline.html` (~38-39), `app/guide_content.py` (~908), `tests/test_b41b.py`, `CLAUDE.md`
