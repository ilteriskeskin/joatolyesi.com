---
type: guide
target: rehber şablonu title/meta (guide_detail) — bokken, kendo, taekwondo
discipline: bokken, kendo, taekwondo
status: verified
---

# B-37: Rehber sayfaları için SEO title + meta (TR/EN), onaylı metin

Karakterler python len() ile sayıldı (boşluk ve " | Joryu" dahil). Title ≤60, meta 120-155. Render sonrası (HTML escape) uzunluk tekrar sayılmalı.

## 1. /guide/bokken

| Alan | Metin | Karakter |
|---|---|---|
| TR title | Bokken Suburi Nasıl Çalışılır? 12 Haftalık Program \| Joryu | 58 |
| TR meta | Bokken nedir, suburi nasıl çalışılır? Iwama aiki-ken'in 7 suburisi ve happo giri, 5 temel kamae; tek başına çalışanlar için 12 haftalık program. | 144 |
| EN title | Bokken Suburi: 7 Suburi, Kamae, 12-Week Plan \| Joryu | 52 |
| EN meta | How to start with a bokken: the 7 suburi of Iwama aiki-ken, happo giri and five basic kamae, plus a 12-week plan for solo practice. Grip tips included. | 151 |

## 2. /guide/kendo

| Alan | Metin | Karakter |
|---|---|---|
| TR title | Kendo Suburi ve Nihon Kendo Kata Rehberi \| Joryu | 48 |
| TR meta | Kendo nedir? Tek başına çalışılan suburi, ashi sabaki ve kirikaeshi ile Nihon Kendo Kata özetleri; günde 100 suburilik solo çalışma programı. | 141 |
| EN title | Kendo Suburi and Nihon Kendo Kata Guide \| Joryu | 47 |
| EN meta | What is kendo? Solo suburi, footwork and kirikaeshi, short summaries of the Nihon Kendo Kata and a daily routine of 100 suburi. | 127 |

## 3. /guide/taekwondo

| Alan | Metin | Karakter |
|---|---|---|
| TR title | Taegeuk 1-8 Poomsae Listesi ve Rehberi \| Joryu | 46 |
| TR meta | Taegeuk 1'den 8'e poomsae'ler sırasıyla: her formun öne çıkan teknikleri, tekme ve duruş sözlüğü, tek başına çalışmak için günlük program. | 138 |
| EN title | Taegeuk Poomsae List: Taegeuk 1-8 Guide \| Joryu | 47 |
| EN meta | Kukkiwon's colour-belt poomsae in order, Taegeuk 1-8: key techniques of each form, kicks and stances, and a daily solo practice plan. | 133 |

## Denetim — 2026-11-23
- Sonuç: DÜZELTİLDİ (3 sayfa onaylı; kod değişmedi)
- Vaatler: her title/meta vaadi `app/guide_content.py` GUIDE/PROGRAMS içinde tek tek bulundu (7 suburi grubu, 5 kamae maddesi, happo giri, 12 hafta TR+EN, EN grip cümlesi + ipucu; kendo suburi/ashi sabaki/kirikaeshi grupları, kata özetleri, 30+30+20+20=100; Taegeuk 1-8 özetleri, chagi/seogi grupları, günlük program).
- Bokken "7 suburi" ⚠️: 7 ken suburi Iwama çizgisinin müfredatı olarak geçer (Takemusu Iwama "Iwama style bukiwaza"); aikido genelinde tek standart değil. "Aiki-ken'in 7 suburisi" → "Iwama aiki-ken'in 7 suburisi" (TR+EN).
- Bokken "5 kamae" ⚠️: beş kamae (jodan, chudan, gedan, hasso, waki) kendo/Japon kılıcının klasik beşlisi; aiki-ken'e özgü kodlanmış bir set olduğuna kaynak yok (Aikido Australia müfredatı yalnız chudan/jodan/gedan anıyor). "Aiki-ken'in 5 kamae'si" → "5 temel kamae" / "five basic kamae".
- Kendo ✅ "Nihon Kendo Kata" doğru ad (AJKF İngilizcesi "Nippon"; ikisi de geçerli, sayfa ile tutarlı). ⚠️ "başlangıç programı": sayfa programı başlangıç diye etiketlemiyor → "solo çalışma programı".
- Taekwondo ⚠️: Taegeuk 1-8 renk kuşağı seti Kukkiwon müfredatıdır (önceki blog denetiminde Kukkiwon + WT kuralları + British Taekwondo ile doğrulandı); "WT colour-belt" → "Kukkiwon's colour-belt". TR title "Taegeuk Poomsae Sırası" hareket sırası (adım adım döküm) beklentisi yaratır, sayfa döküm vermiyor → "Taegeuk 1-8 Poomsae Listesi ve Rehberi"; meta "sırasıyla" ile formların sırası olduğu netleşti.
- Kapsam dışı, içerik denetimine not: sayfa TR intro "Kukkiwon (WT)" eşitlemesi gevşek; Taegeuk 8 "Renk kuşağı" etiketi + "Siyah kuşak sınavının katası" notu çelişkili görünüyor; kendo Kata 4-7 özetindeki "kaeshi" ifadesi ve bokken "Seigan / Chudan" eşitlemesi kaynakla ayrıca kontrol edilmeli.
- Kaynaklar (açıldı, 2026-11-23): https://takemusu-iwama-aikido.org/?p=305, https://aikidoaus.com.au/library/aiki-ken-curriculum/, (zayıf, beş kamae için) https://en.wikipedia.org/wiki/Kamae; Taegeuk/Kukkiwon ve Nippon Kendo Kata için content/verified/2026-11-21-blog-bokken-kendo-tkd.md kaynakları.
