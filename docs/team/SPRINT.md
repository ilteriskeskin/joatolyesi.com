# Aktif Sprint — 2026-11-25

Dal: `team/sprint-2026-11-25` (`main`'den; 11-22/23/24 dalları merge edildi). Push, deploy ve prod erişimi yok, `.env` okunmaz.
Planı orkestratör yazdı (kullanım tasarrufu).

## İş 1: B-41b — 30 günlük karate programı içeriği (TR) — `content-writer` → `fact-checker`
B-41'de bokken tamamlandı; sıradaki branş karate (GSC gösterimlerinin büyük kısmı karate/taekwondo). Bu sprint yalnız içerik: taslak → doğrulama → `content/verified/`. Kod (program seed + `/programs` listesi) sonraki sprint.
Hipotez: karate sayfalarına gelen arama trafiğine somut, ücretsiz bir 30 günlük hedef sunulursa karate kayıtları ve `program_enroll` artar. Ölçüt: yayından 4 hafta sonra karate programı `program_enroll` sayısı.

## Sonuç
Fact-checker: ONAY (düzelterek) → `content/verified/2026-11-25-30-gun-karate-programi.md`. Taikyoku Shodan 20 hareket / kiai 8-16 doğrulandı; kaynaksız ölçüler çıkarıldı. Yan bulgu: canlı rehberde Taikyoku Shodan 7-8. satır yönleri ters (B-42). Kod değişikliği yok, QA gerekmedi.
