# Metrikler

İlteriş haftada bir günceller: GA4 + `scripts/weekly_metrics.py` çıktısı.

DB metrikleri (salt okuma; demo + sahip hesabı hariç; varsayılan son tamamlanan Pazartesi-Pazar haftası):

```
docker compose exec app python scripts/weekly_metrics.py [--week-start YYYY-MM-DD]
```

Çıktının ilk satırı aşağıdaki tabloya yapıştırılır; GA sütunları (`—`) GA4'ten elle doldurulur.

Ekip bu dosyayı **okur**, rakam uydurmaz. Bir hafta boşsa PO raporda ister.

**Kuzey yıldızı:** haftalık aktif pratisyen (o hafta ≥1 pratik kaydı olan gerçek kullanıcı; demo hesaplar hariç).

## Haftalık tablo

| Hafta | GA aktif kull. (28g) | Yeni kull. | Ort. etkileşim | Google organik oturum | Instagram oturum | Yeni kayıt | Haftalık aktif pratisyen | Not |
|---|---|---|---|---|---|---|---|---|
| 2026-10-26 (DB) | — | — | — | — | — | 0 | 0 | weekly_metrics.py: ilk seans n=0, D7 n=0. Tüm zamanlar: 10 gerçek kullanıcı, 19 pratik kaydı (demo 7 + sahip hariç). |
| 2026-11-02 (DB) | — | — | — | — | — | 1 | 1 | weekly_metrics.py (2026-11-11 çalıştırıldı): yeni kayıt 1, ilk seansa 0/1, 24s içinde 0/1; D7 n=0. Toplam 11 kullanıcı, 21 pratik kaydı. |
| 2026-10-26 (DB, yeniden) | — | — | — | — | — | 0 | 1 | 2026-11-11 yeniden çalıştırma: aktif 1, toplam 20 kayıt (ilk ölçümde 0 / 19; sonradan geriye tarihli kayıt girilmiş olabilir). |
| 2026-11-02 (başlangıç) | 40 | 38 | 20 sn | 17 | ~5 | ? | ? | Geri gelen kullanıcı ≈ 0. Ashburn/Altoona/San Jose/Dublin büyük ihtimalle bot veya veri merkezi. "Pratik" sayfası 3 kullanıcı. |
| 2026-11-21 (GA+GSC, son 28 gün) | 129 (önceki 28g: 42, +%207) | 126 (37) | 16 sn (37 sn) | 20 oturum (24) | Organic Social 39 oturum (12) | GA sign_up: 4 kullanıcı | GA practice_logged: 5 kullanıcı, 26 olay | Oturum 161 (63). Etkileşimli oturum 65 (24). Unassigned 25 oturum (program/daily_kata/dashboard kaynaklı geri dönüşler). GSC: tıklama 13 (8), gösterim 1.700 (1.320), TO %0,8 (%0,6), ort. konum 12,4 (8,8). Blog: 6 görüntüleme. GA "Önemli faaliyetler" 0: key event işaretlenmemiş. China/Ashburn kaynaklı bir kısım bot olabilir. Ekip (Claude) GA4/GSC'den okudu. |

## Başlangıç notları (2026-11-02, son 28 gün GA4)

- En çok görüntülenen: Pratik (16), Landing EN (13), Kata ve suburi kütüphanesi (11), Landing TR (8), Jodo rehberi (4), Bokken (4), Kokutsu dachi/Karate (3).
- Landing hemen çıkma oranı: %66-75.
- Kaynaklar (oturum): google/organic 17, direct 14, instagram 4+1, facebook 3+3+2, threads 2.
- **GA4'te özel olay yok:** kayıt ve pratik kaydı GA'da ölçülmüyor. Dönüşüm hunisi şu an görünmez (bkz. BACKLOG B-01).

## GA4 olayları

Deploy sonrası GA4'e düşen özel olaylar (parametrelerde kişisel veri yok; admin sayfalarında GA yüklenmez):

| Olay | Ne zaman | Parametreler |
|---|---|---|
| `sign_up` | Kayıttan sonraki ilk sayfa yüklemesinde, bir kez (yenilemede tekrarlanmaz) | `method: email`, `discipline` |
| `practice_logged` | Dashboard'dan pratik kaydı (HTMX) veya kata sayfasında "Bugün bunu çalıştım" | `discipline`, `minutes`, `source: dashboard \| kata \| first_session \| program` |
| `share_card` | Paylaş (native), X, WhatsApp veya kart indirme tıklaması | `method: native \| x \| whatsapp \| download`, `context: dashboard \| profile` |
| `pwa_install` | Tarayıcının `appinstalled` olayı (iOS Safari bu olayı vermez, oradaki yüklemeler ölçülmez) | — |
| `program_enroll` | Programa ilk kayıtta (`/programs/<slug>/enroll`), yönlendirilen gün sayfasında bir kez; tekrar POST'ta gönderilmez | `program` (slug, ör. `30-day-jo-suburi`) |
| `program_day_complete` | Bir günün ilk kez tamamlanmasında, ardından açılan program sayfasında bir kez (aynı anda `practice_logged`, `source: program`, dakika 12 / tekrar günü 20 de gider) | `program` (slug), `day` (1-30) |

**İlteriş yapacak:** GA4 → Yönetici → Etkinlikler'de `sign_up`, `practice_logged` ve `program_enroll`'ı **Key event** (anahtar etkinlik) olarak işaretle. İlk anlamlı veri deploy'dan ≥1 hafta sonra.
