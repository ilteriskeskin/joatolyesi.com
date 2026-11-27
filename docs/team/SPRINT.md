# Aktif Sprint — 2026-11-27

Dal: `team/sprint-2026-11-27` (`team/sprint-2026-11-26` üstünden; 11-25 ve 11-26 henüz merge edilmedi). Push, deploy ve prod erişimi yok, `.env` okunmaz.
Planı orkestratör yazdı (kullanım tasarrufu).

## İş 1: B-41b kod — 30 günlük karate programı — developer → fact-checker (EN) → qa-reviewer
Onaylı içerikten (`content/verified/2026-11-25-30-gun-karate-programi.md`) seed + `/programs` ve karate rehberinde görünürlük.
Hipotez: karate/taekwondo arama trafiği (GSC) ilk kez bir programa bağlanır; rehberden programa geçiş artar. Ölçüt: deploy sonrası 2 haftada `30-day-karate-kihon`'a başlayan kullanıcı sayısı ve /guide/karate → /programs tıklaması.

## Sonuç
Seed + karate pratik kaydı + sitemap + 3 UI metni (TR/EN). Belgede kısaltılmış olan EN gün şablonları developer tarafından yazıldı, fact-checker ONAY (düzelterek: "Öneri: …" cümle yapısı) verdi. QA: GEÇTİ, 375px'te /programs ve program sayfası taşmasız. Testler 176 geçti. Migration yok.
