# Aktif Sprint — 2026-12-02

Dal: `team/sprint-2026-12-02` (`team/sprint-2026-12-01`'in üstünden; o dal merge edilmedi, zincirde 1 dal bekliyor). Push, deploy ve prod erişimi yok, `.env` okunmaz.
Plan: product-owner seçti, orkestratör dosyaya yazdı. Kullanım tasarrufu: tek iş. Yeni metin yazılmaz; yalnız mevcut `Program` kaydı ve mevcut i18n anahtarları kullanılır.

## Hedef
Jo dışı branşta (bokken, karate, taekwondo) kayıtlı olmayan kullanıcı dashboard'da kendi branşının 30 günlük programını görsün; programlar varken dashboard yalnız jo'yu öneriyor, bu bir akış sızıntısı.

## İş 1 — B-43b dashboard branş kartı (developer → qa-reviewer)
Hipotez: Branşına uygun program kartı, bokken/karate/taekwondo kullanıcılarında kayıttan programa geçişi artırır. Ölçüt: deploy sonrası 2 haftada bu üç program için `program_enroll` (jo hariç).

Kabul kriterleri:
- `app/routers/practice.py` (~satır 150): `program_card`, `user.discipline`'e göre seçilir; eşleme `PROGRAM_DISCIPLINE` (`app/routers/programs.py:42`) tersinden alınır, çift kaynak yaratılmaz. Programı olmayan branşta (kendo, iaido, jodo vb.) kart gösterilmez. Mevcut koşullar (kayıtlı değil, `pro_enabled`/`is_pro`, `is_published`) korunur.
- `app/templates/_practice_panel.html` (satır 20): **gerek kalmadı** (`dashboard.html:46-49` aikijo dışı branşlar için compact kartı zaten include ediyor; panel de değişseydi kart iki kez çıkardı). Planlanan: kart koşulu `user.discipline == 'aikijo'` yerine "program_card var" olur; `fs_program` (ilk seans = programın 1. günü) mantığı yalnız aikijo için kalır, bokken/karate/taekwondo'da bozulmaz. `_program_card.html` Program kaydının `title_tr/en` ve mevcut `dash_program_card_title` anahtarını kullanır; yeni metin yok. Enroll formu doğru slug'a gider.
- `tests/test_b43b.py` (yeni): her branş için doğru slug'lı kart, kayıtlı kullanıcıda kart yok (banner kalır), programsız branşta kart yok, aikijo davranışı değişmedi (kart + `fs_program`). `pytest` yeşil.
- 375px'te dashboard bokken/karate/taekwondo kullanıcısıyla taşmaz (yerel önizleme, ayrı DB, sonra silinir).

## Kapsam dışı
B-44 (Taegeuk "18 hareket") ve B-45 (`program_advice_basics_first` poomsae uyumu) metin işleri: content-writer → fact-checker → developer akışı gerektirir, sonraki sprintler. Belgede olmayan metin uydurulmaz.

## Dayanak
Yeni içerik belgesi gerekmez. Programlar onaylı belgelerden seed'lenmiştir: `docs/team/content/verified/2026-11-15-30-gun-bokken-programi.md`, `2026-11-25-30-gun-karate-programi.md`, `2026-11-30-30-gun-taekwondo-programi.md`.

## QA — GEÇTİ
Commit `0d1cd46`. `practice.py`: `program_card` branşa göre (`PROGRAM_DISCIPLINE` tersinden), programsız branşta kart yok. `tests/test_b43b.py` 9 test; pytest 188 geçti. 375px: `/app`'te bokken/karate/taekwondo kullanıcılarında tek doğru kart, yatay taşma yok; geçici DB silindi. Not: dashboard kartında enroll formu yok, `/programs/{slug}`'a link veriyor (aikijo `fs_program` kartı hariç).
