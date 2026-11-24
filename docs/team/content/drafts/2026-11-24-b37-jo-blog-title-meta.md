---
type: blog
target: scripts/seed_blog.py (POSTS[0], "Jo Nedir? Dört Şeftali Ağacından Dojoya") title/meta
discipline: aikijo
status: draft
---

# B-37 (14/15): Jo blog yazısı için SEO title + meta (yalnız TR)

Sprint 2026-11-24. Karakterler python len() ile sayıldı (boşluk dahil). EN sürüm yok, yazılmadı. Yeni olgusal iddia yok; yalnız yazıda geçen bilgiler.

**Hedef sorgu:** jo nedir, jo sopası, jo uzunluğu

| Alan | Metin | Karakter |
|---|---|---|
| TR title | Jo Nedir? Jo Sopasının Uzunluğu, Tarihi ve Seçimi | Joryu | 57 |
| TR meta | Jo nedir? Yaklaşık 128 cm'lik düz Japon sopası jo'nun kısa tarihi, jodo ve aiki-jo geleneği; ilk jo'nuzu seçerken uzunluk, ağaç ve çap. | 135 |

Mevcut: title "Jo Nedir? Dört Şeftali Ağacından Dojoya — Joryu" (47), meta gövdenin ilk 150 karakteri. H1/yazı başlığı değişmez; yalnız `<title>` ve meta description.

## Dayanak (seed_blog.py satırları)
- "Jo nedir", "Japon sopası", "düz": satır 41 ("düz ve tırtıksız bir Japon sopasıdır").
- "128 cm" / "uzunluk": satır 41 ("yaklaşık 128 cm") ve satır 58 ("geleneksel ölçü yaklaşık 128 cm (4 shaku 2 sun 1 bu)"). Title'da sayı yok, yalnız "Uzunluğu"; meta'da "Yaklaşık 128 cm'lik".
- "kısa tarihi": satır 43 başlığı "Kısa tarih" ve 45.
- "jodo ve aiki-jo geleneği": satır 47-48 (iki gelenek; ayrı maddeler). "fark" denmedi, karşılaştırma iddiası yok.
- "ilk jo'nuzu seçerken uzunluk, ağaç ve çap": satır 56-60 (başlık "İlk jo'nuzu seçerken"; Uzunluk, Ağaç, Çap maddeleri).
- "Seçimi" (title): satır 56-60.

## Fact-checker için kontrol noktaları
1. 128 cm: satır 41 "yaklaşık", satır 58 "geleneksel ölçü"; meta "yaklaşık" ile uyumlu. Önceki denetimde geçtiyse ek iş yok.
2. Meta'da Muso Gonnosuke, Musashi, Ueshiba, 20 suburi vb. kullanılmadı (bilinçli).
3. "Jo sopası" kalıbı: yazıda "sopa" geçiyor (satır 41), "jo sopası" birleşik hali arama terimi; olgusal iddia taşımaz.
4. Render sonrası HTML escape (kesme işareti) ile uzunluk tekrar sayılmalı. Developer/growth: `<title>` ve meta'nın blog şablonunda post bazlı override edilmesi gerekir (şu an gövde ilk 150 karakter).
