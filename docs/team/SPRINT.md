# Aktif Sprint — 2026-11-24

Dal: `team/sprint-2026-11-24` (`team/sprint-2026-11-23` üstünden; 11-22 ve 11-23 dalları henüz merge edilmedi). Push, deploy ve prod erişimi yok, `.env` okunmaz.
Planı orkestratör yazdı (kullanım tasarrufu).

## İş 1: B-37 beşinci parti — jo blog yazısı title/meta (TR) — `content-writer` → `fact-checker` → `developer` → `qa-reviewer`
B-37'de kalan son açık sayfa (kendo-kodachi-1 ertelendi). Şu an başlık "Jo Nedir? Dört Şeftali Ağacından Dojoya — Joryu", meta gövdenin ilk 150 karakteri.
Hipotez: "jo nedir / jo sopası / jo uzunluğu" sorgusuna cevap veren title/meta TO'yu artırır. Ölçüt: 4 hafta sonra bu sayfanın GSC TO'su.

## Sonuç
Fact-checker: ONAY (düzelterek). QA: GEÇTİ. Testler 47 geçti, 127 atlandı (Docker kapalı; yeni test de atlananlarda, QA şablonu Jinja ile doğrudan render etti). Görünür UI değişmedi. Commit `a2b9c0b`.
