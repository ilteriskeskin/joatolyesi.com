# Aktif Sprint — 2026-11-23

Dal: `team/sprint-2026-11-23` (`team/sprint-2026-11-22` üstünden; o dal henüz merge edilmedi). Push, deploy ve prod erişimi yok, `.env` okunmaz.
Planı orkestratör yazdı (kullanım tasarrufu).

## İş 1: B-37 dördüncü parti — `/guide/bokken`, `/guide/kendo`, `/guide/taekwondo` title/meta (TR+EN) — `content-writer` → `fact-checker` → `developer` → `qa-reviewer`
Üç rehber zaten dolu (program, kata, teknik, ipucu); eksik olan soruya cevap veren başlık ve açıklama. Şu an başlık "Kendo — Branş Rehberi — Joryu", meta intro'nun kesilmiş hâli. GSC gösterimi: bokken 217, kendo 90, taekwondo 85 (2026-11-12 analizi).
Hipotez: sorguyla eşleşen title/meta TO'yu artırır. Ölçüt: 4 hafta sonra bu üç sayfanın TO'su (GSC).

## Sonuç
Fact-checker: ONAY (düzeltilerek). QA: GEÇTİ. Testler 47 geçti, 126 atlandı (Docker kapalı; yeni test de atlananlarda). QA şablonu 7 rehber × TR/EN için doğrudan render etti. 375px kontrolü yapılamadı (yalnız head etiketleri değişti). Commit `0b90428`.
