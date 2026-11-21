# Aktif Sprint — 2026-11-21

Dal: `team/sprint-2026-11-21` (`origin/main`'den; önceki sprint dalları merge edildi). Push, deploy ve prod erişimi yok, `.env` okunmaz.
Planı orkestratör yazdı (kullanım tasarrufu).

## İş 1: B-41a-3 — bokken rehberi "7 Suburi" kartları — `content-writer` → `fact-checker` → kod → `qa-reviewer`
`app/guide_content.py` içindeki iki kart, onaylı belgelerle (`verified/2026-11-15-30-gun-bokken-programi.md`, `verified/2026-11-18-bokken-suburi-en.md`) uyumlu hâle getirilecek.

## Sonuç
Fact-checker: ONAY (iki küçük TR düzeltmesiyle). Metin koda birebir girdi. QA: GEÇTİ (6/6 metin birebir aynı; pytest 45 geçti, 120 atlandı çünkü test Postgres'i çalışmıyordu). Commit `5aae385`.
