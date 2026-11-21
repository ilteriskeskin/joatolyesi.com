---
type: guide
target: app/guide_content.py (bokken, techniques, grup "7 Suburi", 2 öğe; satır ~232-237)
discipline: bokken
status: verified
---

# B-41a-3: Bokken rehberi "7 Suburi" kartları — onaylı metin

Kaynak taslak: `docs/team/content/drafts/2026-11-21-b41a-3-bokken-rehberi-suburi.md`.
Dayanak: **P** = `content/verified/2026-11-15-30-gun-bokken-programi.md` (§1, §2, §3, §4, gün şablonu, numaralandırma notu), **E** = `content/verified/2026-11-18-bokken-suburi-en.md`; `app/seed.py` BOKKEN suburi 1-7 metinleri bu belgelerle birebir.
Yeni teknik iddia yok. Terimler makronsuz.

## Öğe 1

`name`: `Ichi no suburi`

**detail.tr**

> Hanmi duruştan tek, düz shomen kesişi: tepeden aşağı dikey kesiş. 30 günlük programda ilk hafta yalnız bu suburi'ye ayrılır; önce ichi, sonra sırayla 2-7 eklenir.

**detail.en**

> A single, straight shomen cut (a vertical cut from overhead down), made from hanmi stance. In the 30-day program the first week is spent on this suburi alone; then 2-7 are added in order.

## Öğe 2

`name`: `Ni — Shichi (nana) no suburi`

**detail.tr**

> Ni: sağ ayakla geri adımda kılıç başın üstüne kalkar, öne adımla düz shomen kesişi. San: geri adımda kılıç kalkıp sağ yana, uyluk hizasına (waki gamae) iner, öne adımla shomen kesişi; bazı dojolar bunu gedan'a geri adımla öğretir. Yon: ilerlerken sağ-sol duruş değiştirerek art arda shomen kesişi. Go: ilerlerken sağa ve sola dönüşümlü, başın yanına yönelen çapraz kesişler. Roku: her kesişin ardından tsuki, sağ ve sol tarafta dönüşümlü. Shichi (nana): sağ duruşta kesiş, öne adımla sol duruşta tsuki; ilerleyerek tekrarlanır. Kaynaklar ayrıntıda ayrışabilir; öğrendiğin çizgiyi izle. Bir hareketi henüz hocandan öğrenmediysen önce ona danış.

**detail.en**

> Ni: step back with the right foot as the sword rises overhead, then step forward with a straight shomen cut. San: step back, raise the sword and lower it to the right side at thigh height (waki gamae), step forward with a shomen cut; some dojos teach it to gedan on the step back. Yon: advancing, switching between right and left stance, with continuous shomen cuts. Go: advancing, alternating right and left diagonal cuts aimed at the side of the head. Roku: a thrust (tsuki) after every cut, repeated alternately on the right and left. Shichi (nana): cut in the right stance, then step forward and thrust (tsuki) in the left stance, repeated while advancing. Sources can differ in detail; follow the line you were taught. If you haven't learned a movement from a teacher yet, ask yours first.

## Denetim — 2026-11-21
- Sonuç: DÜZELTİLDİ (iki küçük TR düzeltmesi; teknik içerik değişmedi).
- Öğe 1 ✅ ilk cümle P §4.1 / E `bokken-shomen-suburi` ile birebir (parantez yerine iki nokta). "İlk hafta yalnız ichi; sonra sırayla 2-7" ✅ P §1 açıklaması, P §2 hafta 1, P §3 gün 1-7 (ni gün 8, san 11, yon 15, go 17, roku 22, shichi 24: sıra doğru).
- Öğe 1 çıkarılanlar ✅ doğru: "chudan hizasında durur", "diz-kalça-omuz aynı anda düşer", "kol gücüyle kesme" kaynaksız (B-41a-2'de seed'den de çıkarılmıştı); "ilk ay sadece bunu çalışmak meşrudur" P §2 ile çelişiyordu.
- Öğe 2 ✅ ni, yon, go, roku, shichi P §4.2/4-7 ve E ile anlamca birebir. Aikido Australia adı ve "hocanın çizgisini izle" kartta genel cümleye taşınmış; çelişki yok.
- Öğe 2 düzeltme 1: San TR'de "kaldırılıp" düşmüştü (EN'de "raise" var, P §4.3'te var). "kılıç kalkıp sağ yana ... iner" yapıldı.
- Öğe 2 düzeltme 2: "henüz öğrenmediysen önce hocana danış" → "henüz hocandan öğrenmediysen önce ona danış" (P gün şablonu ve kartın EN'i ile aynı koşul).
- Ad "Ni — Shichi (nana) no suburi" ✅ P §4.7 başlığı ve seed suburi 7 başlığıyla tutarlı. Eski "savuşturma/deflection", "videodan öğren", "yazılı tarif yanlış alışkanlık oturtur" ifadelerinin çıkarılması ✅ doğru (hiçbir onaylı belgede yok; 2026-11-15 audit satırıyla da tutarlı).
- Güvenlik ✅ sağlık tavsiyesi yok, "hocana danış" koşullu. Telif ✅ alıntı yok.
- Uzunluk notu: öğe 2 TR ~95, EN ~130 kelime; rehber kartı için uzun ama doğruluk açısından sorun yok. Kısaltma istenirse yalnız cümle silinerek yapılmalı (yeni ifade eklenmeden); ör. yalnız ni-san-yon bırakılıp geri kalanı suburi kartlarına yönlendirmek. Karar developer/İlteriş.
- Kaynak notu: bu denetimde onaylı iç belgeler (P, E) ve seed.py karşılaştırıldı; dış kaynaklar 2026-11-15 ve 2026-11-18 denetimlerinde açılmıştı, yeni dış iddia olmadığı için yeniden açılmadı.
