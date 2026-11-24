---
type: blog
target: scripts/seed_blog.py (POSTS[0], "Jo Nedir? Dört Şeftali Ağacından Dojoya") title/meta
discipline: aikijo
status: verified
---

# B-37 (14/15): Jo blog yazısı için SEO title + meta (yalnız TR), onaylı metin

Karakterler python len() ile sayıldı (boşluk ve " | Joryu" dahil). Title ≤60, meta ≤155. EN sürüm yok. H1/yazı başlığı değişmez; yalnız `<title>` ve meta description. Render sonrası (HTML escape) uzunluk tekrar sayılmalı.

| Alan | Metin | Karakter |
|---|---|---|
| TR title | Jo Nedir? Jo Sopasının Uzunluğu, Hikâyesi ve Seçimi \| Joryu | 59 |
| TR meta | Jo nedir? Yaklaşık 128 cm'lik düz Japon sopası jo'nun kısa tarihi, jodo ve aiki-jo gelenekleri; ilk jo'nuzu seçerken uzunluk, ağaç ve çap. | 138 |

Developer/growth notu: blog şablonunda `<title>` ve meta'nın post bazlı override edilmesi gerekir (şu an meta gövdenin ilk 150 karakteri).

## Denetim — 2026-11-24
- Sonuç: DÜZELTİLDİ (kod değişmedi)
- Vaatler: her title/meta ifadesi seed_blog.py jo yazısında var: tanım ve "düz ... Japon sopası" (satır 41), "Kısa tarih" bölümü (43-45), jodo/jojutsu ve aiki-jo maddeleri (47-48), "İlk jo'nuzu seçerken" Uzunluk/Ağaç/Çap (56-60). Yeni olgusal iddia yok.
- "Yaklaşık 128 cm" ✅: gövdede "yaklaşık" ve "geleneksel ölçü ... (4 shaku 2 sun 1 bu)" olarak geçiyor; 2026-11-05 denetiminde kaynak açılarak doğrulandı (4,21 shaku × 30,3 cm ≈ 127,6 cm). Meta "yaklaşık" ile tanım cümlesinde gövdeyle birebir; kesinlik abartısı yok.
- TR title "Tarihi" ⚠️: gövdedeki tarih bölümü tek bir köken hikâyesi ("en bilinen hikâyesi", "rivayete göre") ve bugünkü iki gelenek; başlıktaki yalın "Tarihi" genel bir tarih anlatısı vaadi gibi okunuyor, "Kısa Tarihi" 62 karakterle sınırı aşıyor → "Hikâyesi" (gövdenin kendi kelimesi, rivayet çerçevesiyle uyumlu). Meta'daki "kısa tarihi" bölüm başlığı "Kısa tarih" ile uyumlu, kaldı.
- TR meta ⚠️ dil: iki ayrı gelenek anıldığı için "aiki-jo geleneği" → "aiki-jo gelenekleri". "Fark/karşılaştırma" iddiası yok, kaldı.
- Muso Gonnosuke, Musashi, Ueshiba, 20 suburi meta'da yok (bilinçli, doğru); "jo sopası" arama kalıbı, olgusal iddia taşımıyor.
- Kaynaklar: yeni kaynak açılmadı (yeni iddia yok); 128 cm ve tarih bölümü için content/verified/2026-11-05-jo-yazisi-duzeltme.md kaynakları.
