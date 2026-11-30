---
type: guide
target: app/seed.py (Program "30-day-taekwondo-kibon": program satırı + 30 ProgramDay), app/guide_content.py#PROGRAMS["taekwondo"] (ikincil)
discipline: taekwondo
status: draft
---

# 30 Günlük Taekwondo Başlangıç Programı (Kukkiwon / WT temelli) — taslak

Şablon: onaylı karate programı (B-41a/b yapısı). Gün planı, tekrar sayıları ve süreler Joryu'nun
pedagojik tasarımıdır (B-33 tavsiyesi), teknik iddia değildir. Sayaç ve kilit yok. Partnerli
çalışma (kyorugi, hosinsul) yok. Çerçeve: yanında hocan yoksa buradan, temelden başla; hocan
varsa onun çizgisi önceliklidir. Terimler Romanize Korece, tutarlı (ap seogi, ap kubi, arae makki).
Poomsae olarak yalnız Taegeuk 1 (Il Jang) var; adım dökümü bu programda yazılmaz, uygulama kata sayfasındaki
dökümü kullanır. Bölüm numaralaması kaynak doğrulamasına kadar bu metne girmez (bkz. [DOĞRULANAMADI]).

## 1. Program açıklaması

```python
description_tr=(
    "Bir ay boyunca her gün yapılandırılmış taekwondo temel çalışması (Kukkiwon / WT temelli). "
    "Önce duruşlar, bloklar ve yumruk, sonra öne tekme (ap chagi); son haftada ilk poomsae Taegeuk 1 (Il Jang). "
    "Günde yaklaşık 10-20 dakika; tekrar sayıları tavsiyedir."
),
description_en=(
    "One month of daily, structured taekwondo basics (Kukkiwon/WT-based): stances, blocks and the punch first, "
    "then the front kick (ap chagi); the first poomsae, Taegeuk 1 (Il Jang), in the last week. "
    "About 10-20 minutes a day; rep counts are suggestions."
),
```

## 2. WEEKS

```python
TKD_WEEKS = [
    ("Stances and first techniques", "Duruşlar ve ilk teknikler"),        # gün 1-7
    ("Blocks and punch combinations", "Bloklar ve yumruk birleşimleri"),  # gün 8-14
    ("Front kick (ap chagi)", "Öne tekme (ap chagi)"),                    # gün 15-21
    ("First poomsae — Taegeuk 1", "İlk poomsae — Taegeuk 1"),             # gün 22-28
    # Gün 29-30: "Joining: basics and poomsae" / "Birleştirme: temel ve poomsae"
]
```

## 3. Gün planı (30 gün)

| Gün | Odak TR | Focus EN |
|---|---|---|
| 1 | Hazır duruşu (junbi seogi) ve ap seogi (yürüyüş duruşu): duruşu kur, yavaş ağırlık aktarımı | Ready stance (junbi seogi) and ap seogi (walking stance): set it, slow weight shift |
| 2 | Ap seogi'de adım adım yürü, sağ-sol; bakış ve duruş yüksekliği sabit | Walk in ap seogi, both sides; steady gaze and height |
| 3 | Ap kubi (ön duruş) tanışma: duruşu zorlamadan kur | Meet ap kubi (front stance): set it without forcing |
| 4 | Ap seogi ve ap kubi arasında geçiş | Transition between ap seogi and ap kubi |
| 5 | Momtong jireugi (gövdeye yumruk): yumruk ve karşı elin kalçaya çekilişi | Momtong jireugi (middle punch): fist and pulling hand |
| 6 | Momtong jireugi ap kubi'de, sağ-sol, yavaş ve kontrollü | Momtong jireugi in ap kubi, both sides, slow and controlled |
| 7 | Tekrar günü (hafta 1) | Review day (week 1) |
| 8 | Duruş ısınma, sonra arae makki (aşağı blok) tanışma | Stance warm-up, then meet arae makki (low block) |
| 9 | Arae makki: kol yolu, sağ-sol | Arae makki: arm path, both sides |
| 10 | Arae makki + momtong jireugi, dönüşümlü | Arae makki + momtong jireugi, alternating |
| 11 | Momtong makki (gövde bloğu) tanışma | Meet momtong makki (middle block) |
| 12 | Momtong makki: kol yolu, sağ-sol | Momtong makki: arm path, both sides |
| 13 | Arae makki + momtong makki + momtong jireugi, bir hat boyunca | Low block + middle block + punch along a line |
| 14 | Tekrar günü (hafta 2) | Review day (week 2) |
| 15 | Ap chagi için hazırlık: hafif dinamik esneme, denge, diz çekme | Prep for ap chagi: light dynamic stretching, balance, knee lift |
| 16 | Ap chagi tanışma: yavaş, alçak hedefle; diz yukarı, ayak topuyla it | Meet ap chagi: slow, low target; knee up, push with the ball of the foot |
| 17 | Ap chagi: iki bacak, geri çekiş ve ayağı yere kontrolle koyma | Ap chagi, both legs: retract and place the foot with control |
| 18 | Ap chagi: duran destek ayağında denge ve duruş yüksekliği | Ap chagi: supporting-leg balance and steady height |
| 19 | Ap chagi + momtong jireugi, dönüşümlü | Ap chagi + momtong jireugi, alternating |
| 20 | Blok + ap chagi + yumruk, kısa bir hat boyunca | Block + ap chagi + punch along a short line |
| 21 | Tekrar günü (hafta 3: bloklar, ap chagi) | Review day (week 3: blocks, ap chagi) |
| 22 | Temel ısınma (duruş, blok, yumruk, ap chagi), sonra Taegeuk 1 tanışma: yalnız bu haftanın tekniklerinden kurulu | Basics warm-up, then meet Taegeuk 1: built from this month's techniques |
| 23 | Taegeuk 1: zemin deseni (hat yapısı), yürüyerek, teknik yapmadan | Taegeuk 1: walk the floor pattern without techniques |
| 24 | Taegeuk 1: ilk bölüm, sayarak (bölüm sınırı kata sayfasındaki dökümden) | Taegeuk 1: first section, counting (boundary per the kata page) |
| 25 | Taegeuk 1: ikinci bölüm, sayarak | Taegeuk 1: second section, counting |
| 26 | Taegeuk 1: baştan sona, yavaş, sayarak | Taegeuk 1: full, slow, counting |
| 27 | Taegeuk 1: akışla; sayma bırakılabilir | Taegeuk 1: flowing; counting optional |
| 28 | Tekrar günü (hafta 4: Taegeuk 1) | Review day (week 4) |
| 29 | Temel tam sıra (duruş, blok, yumruk, ap chagi) + Taegeuk 1 | Full basics run + Taegeuk 1 |
| 30 | Temel + Taegeuk 1, sakin tempoda; ilerlemeni kaydet | Basics + Taegeuk 1, calm tempo; log your progress |

Sıralama ilkesi: önce temel (duruş, blok, vuruş), sonra poomsae (B-33). Taegeuk 1 yalnız 22. günden sonra gelir.
Program sonrası öneri (zorunluluk değil): Kukkiwon sisteminde renk kuşağı poomsae'leri Taegeuk 1-8 sırasıyla çalışılır,
sıradaki Taegeuk 2'dir [^kuk][^wt]; hocan varsa onun sırasını izle.

### Gün metni şablonları

```python
# Tekrar günü (day_num in 7, 14, 21, 28)
content_tr = (f"Hafta teması: {theme_tr}. Bugün tekrar günü. 5 dakika ısın (bilek, omuz, kalça, diz, ayak bileği). "
  "Sonra bu haftanın tekniklerini 10 dakika yavaş ve bilinçli tekrar et. "
  "Yarı hız, tam dikkat. 5 dakika serbest hareketle bitir. "
  "Duruşları ve tekmeleri zorlama; rahatsızlık hissedersen dur ve hocana danış.")

# Normal gün (gün 29-30'da theme = "Birleştirme: temel ve poomsae" / "Joining: basics and poomsae")
content_tr = (f"Hafta teması: {theme_tr}. 5 dakika ısın (bilek, omuz, kalça, diz, ayak bileği). "
  f"Ana çalışma: {focus_tr}. Her hareket için en az 10 tekrar önerilir (tekmelerde her bacak için); "
  "ihtiyacın kadar set yap, son set ilkinden yavaş olsun: hızdan önce doğru form. "
  "Duruşları ve tekmeleri zorlama; rahatsızlık hissedersen dur ve hocana danış. "
  "Yanında hocan varsa onun çizgisi önceliklidir; hocan yoksa buradan, temelden başla. "
  "Bitirince seansını kaydet.")
# EN: aynı yapı; "At least 10 reps per movement (per leg for kicks) is a suggestion... Don't force the stances
# or kicks; if something feels wrong, stop and ask your teacher. If you have a teacher, follow their line;
# if not, start here, from the basics."
```

Poomsae günlerinde (24-27) "her hareket için en az 10 tekrar" yerine "bölümü (24-25) / poomsae'yi (26-27)
baştan sona en az 10 kez" yazılır (tavsiye). Tekme günlerinde (15-20) ilk setler alçak hedef ve yarı hızdadır.

## 4. Hareket açıklamaları (sade)

1. **Ap seogi (yürüyüş duruşu).** Ayaklar öne-arkada, kısa bir adım uzunluğunda; ağırlık iki ayağa yakın dağılır. Poomsae'de en sık duruşlardandır.[^kuk][^wt]
2. **Ap kubi (ön duruş).** Ön diz bükük, arka bacak daha gergin; ap seogi'den daha uzun ve ağırlığın büyük kısmı öndedir.[^kuk][^wt]
3. **Arae makki.** Aşağı blok; Taegeuk 1'de öğrenilen temel bloklardandır.[^kuk][^wt]
4. **Momtong makki.** Gövde seviyesi blok.[^kuk][^wt]
5. **Momtong jireugi.** Gövdeye düz yumruk; karşı el kalçaya çekilir.[^kuk][^wt]
6. **Ap chagi.** Öne tekme: diz yukarı çekilir, ayak topuyla vurulur, bacak kontrolle geri çekilir. Taegeuk 1'in tekmesidir.[^kuk][^wt]
7. **Taegeuk 1 (Il Jang).** Kukkiwon renk kuşağı poomsae'lerinin ilki; temel duruşları, bloğu, yumruğu ve ap chagi'yi içerir.[^kuk][^wt] Adım dökümü bu programda yazılmaz.

Tekrar sayısı: "en az 10" Joryu'nun B-33 tavsiyesidir, kaynaklı değildir.

## EN özet

A 30-day Kukkiwon/WT-based taekwondo program: week 1 stances (ap seogi, ap kubi) and the middle punch; week 2 low and middle blocks combined with the punch; week 3 the front kick (ap chagi), slow and low first; week 4 the first poomsae, Taegeuk 1 (Il Jang); days 29-30 join basics and poomsae. Basics come before poomsae. At least 10 reps per movement (per leg for kicks) is a suggestion; no counter or lock. Solo only, no sparring. Don't force the stances or kicks; if something feels wrong, stop and ask your teacher. If you have a teacher, follow their line; if not, start here, from the basics.

## [DOĞRULANAMADI] ve açık noktalar

- [DOĞRULANAMADI: Taegeuk 1'in tam teknik listesi ve hareket sayısı. Mevcut `guide_content.py` "18 hareket" diyor; programa sayı yazılmadı, 24-25. gün bölme noktası kata sayfasının dökümüne bağlandı. Fact-checker kaynaktan sayıyı ve makul bölme noktasını doğrulayabilirse metne eklenir.]
- [DOĞRULANAMADI: Taegeuk 1'in yalnız ap seogi, ap kubi, arae makki, momtong makki, momtong jireugi, ap chagi içerdiği. Program 22. günde "bu ayın teknikleri" diyor; liste fact-checker'ın resmî Taegeuk 1 tarifiyle karşılaştırması gerekir.]
- Mevcut `guide_content.py` taekwondo satırı (~714+) "ap seogi ağırlıklı" ve "arae makki, momtong jireugi, ap chagi" diyor; bu taslak aynı çizgide ama o satırlar da doğrulamadan geçmedi.
- Mevcut rehberdeki "ap chagi günde 20+20" ve "tek ayak gözler kapalı 30 sn" gibi sayılar Joryu tavsiyesidir; bu programa alınmadı, kaynaksızdır.
- Duruş uzunluk/ağırlık oranı (ör. yüzdeler) bilerek yazılmadı: kaynaklarda okula göre değişebilir.

## Fact-checker için iddia listesi

| # | İddia | Önerilen kaynak | Not |
|---|---|---|---|
| 1 | Kukkiwon/WT sisteminde renk kuşağı poomsae'leri Taegeuk 1-8'dir, sıra Taegeuk 1 → 2 | [^kuk][^wt] | Program sonrası öneri cümlesi |
| 2 | Taegeuk 1 (Il Jang) renk kuşağı poomsae'lerinin ilkidir | [^kuk][^wt] | Bölüm 4, madde 7 |
| 3 | Taegeuk 1 temel duruşları, aşağı/gövde bloğu, gövde yumruğu ve ap chagi içerir (tam liste) | [^kuk][^wt] | [DOĞRULANAMADI] ile işaretli, liste kesin değil |
| 4 | Ap seogi = yürüyüş duruşu, kısa adım uzunluğunda, poomsae'de sık | [^kuk][^wt] | |
| 5 | Ap kubi = ön duruş; ön diz bükük, arka bacak gergin, ağırlık çoğunlukla önde | [^kuk][^wt] | "Çoğunlukla önde" ifadesi kaynakta aranacak |
| 6 | Arae makki = aşağı blok; momtong makki = gövde bloğu | [^kuk][^wt] | |
| 7 | Momtong jireugi = gövdeye düz yumruk; karşı el kalçaya çekilir | [^kuk][^wt] | |
| 8 | Ap chagi: diz yukarı, ayak topuyla vuruş, kontrollü geri çekiş | [^kuk][^wt] | "Ayak topu (ball of foot)" WT dilinde aranacak |
| 9 | Terimlerin yazımı (Il Jang, Taegeuk, ap seogi, ap kubi, arae makki, momtong makki, momtong jireugi, ap chagi) | [^kuk][^wt] | Romanizasyon tutarlılığı |
| 10 | Taegeuk 1'in hareket sayısı (varsa) ve 24-25. gün bölme noktası | [^kuk][^wt] | [DOĞRULANAMADI] |

Teknik olmayan (kaynak aranmaz): gün sıralaması, ≥10 tekrar, ısınma/güvenlik cümleleri, "hocan önce gelir" çerçevesi, "önce temel sonra poomsae" ilkesi (B-33).

## Kaynaklar

Not: Bu kaynaklar önerilir; yazım sırasında sayfa içeriği açılıp satır satır doğrulanmadı, erişim tarihi bu yüzden yok. Fact-checker açıp doğrulamalıdır.

[^kuk]: Kukkiwon (World Taekwondo Headquarters), poomsae ve teknik bölümü / Textbook, https://www.kukkiwon.or.kr, resmî site; Taegeuk poomsae ve temel teknik bölümü. (1; hiyerarşiye göre resmî federasyon)
[^wt]: World Taekwondo, Poomsae rules ve poomsae tanımları, https://www.worldtaekwondo.org, resmî site; "Poomsae" ve "Rules" bölümleri. (1)
