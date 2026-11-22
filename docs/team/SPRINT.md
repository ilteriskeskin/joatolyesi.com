# Aktif Sprint — 2026-11-22

Dal: `team/sprint-2026-11-22` (`origin/main`'den; önceki sprint dalları merge edildi). Push, deploy ve prod erişimi yok, `.env` okunmaz.
Planı orkestratör yazdı (kullanım tasarrufu).

## İş 1: B-37 üçüncü parti — `karate-heian-godan` (TR+EN) — `content-writer` → `fact-checker` → `developer` → `qa-reviewer`
GSC listesinde 70 gösterim, B-37'nin kalan 6 sayfasından şablonu hazır tek kata sayfası. İkinci partideki Heian Sandan düzeni (`app/kata_content.py`) izlenir. Seed'deki kısa açıklama kaynaksız ifade içeriyorsa yalnız silinir.
Hipotez: soruya cevap veren title/meta + dolu sayfa TO'yu artırır. Ölçüt: 4 hafta sonra sayfanın TO'su (GSC).

## Sonuç
Fact-checker: ONAY (düzeltilerek). QA: GEÇTİ (metin birebir; TR adımlarda backtick slug yerine "bkz. Heian Yondan" biçimi, önceki girdilerle aynı). Testler 47 geçti, 125 atlandı (Docker kapalı). Mobil 375px kontrolü yapılamadı. Commit `54aa023`.
