---
type: guide
target: app/seed.py (Program "30-day-taekwondo-kibon": program satırı + 30 ProgramDay), app/guide_content.py#PROGRAMS["taekwondo"] (ikincil)
discipline: taekwondo
status: verified
---

# 30 Günlük Taekwondo Başlangıç Programı (Kukkiwon / WT temelli) — onaylı metin

> **Denetim notu (2026-11-30, fact-checker): DÜZELTİLDİ.**
> Taegeuk 1'in teknik listesi kaynaklarla karşılaştırıldı [^nbc][^nbt][^wpi]: taslakta **eolgul makki
> (yukarı blok) eksikti** ve gövde bloğu Taegeuk 1'de **momtong an makki** (içe gövde bloğu). Program
> 22. günde "bu ayın teknikleri" dediği için 2. haftaya eolgul makki eklendi, momtong makki → momtong an makki.
> Yazım WT kurallarına uyduruldu: **ap kubi → ap gubi** (WT "Ap-gubi", "Arae Makki" yazıyor) [^wtr].
> Kaynaksız kalan ayrıntılar (ağırlık dağılımı, yumrukta karşı elin yeri, hareket sayısı) metinden çıkarıldı.

Kaynak taslak: `docs/team/content/drafts/2026-11-30-30-gun-taekwondo-programi.md`.
Gün planı, tekrar sayıları ve süreler Joryu'nun pedagojik tasarımıdır (B-33 tavsiyesi), teknik iddia
değildir. Sayaç ve kilit yok. Partnerli çalışma (kyorugi, hosinsul) yok. Çerçeve: yanında hocan yoksa
buradan, temelden başla; hocan varsa onun çizgisi önceliklidir. Terimler Romanize Korece, WT yazımıyla
tutarlı (ap seogi, ap gubi, arae makki, momtong an makki, eolgul makki, momtong jireugi, ap chagi).
Poomsae olarak yalnız Taegeuk 1 (Il Jang) var; adım dökümü bu programda yazılmaz, uygulama kata
sayfasındaki dökümü kullanır. Hareket sayısı yazılmaz (bkz. Denetim).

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
| 1 | Hazır duruşu (naranhi seogi, kibon junbi) ve ap seogi (yürüyüş duruşu): duruşu kur, yavaş ağırlık aktarımı | Ready posture (naranhi seogi, kibon junbi) and ap seogi (walking stance): set it, slow weight shift |
| 2 | Ap seogi'de adım adım yürü, sağ-sol; bakış ve duruş yüksekliği sabit | Walk in ap seogi, both sides; steady gaze and height |
| 3 | Ap gubi (ön duruş) tanışma: duruşu zorlamadan kur | Meet ap gubi (front stance): set it without forcing |
| 4 | Ap seogi ve ap gubi arasında geçiş | Transition between ap seogi and ap gubi |
| 5 | Momtong jireugi (gövdeye yumruk): yumruk yolu, yavaş | Momtong jireugi (middle punch): the punch path, slowly |
| 6 | Momtong jireugi ap seogi'de ve ap gubi'de, sağ-sol, yavaş ve kontrollü | Momtong jireugi in ap seogi and ap gubi, both sides, slow and controlled |
| 7 | Tekrar günü (hafta 1) | Review day (week 1) |
| 8 | Duruş ısınma, sonra arae makki (aşağı blok) tanışma | Stance warm-up, then meet arae makki (low block) |
| 9 | Arae makki: kol yolu, sağ-sol | Arae makki: arm path, both sides |
| 10 | Arae makki + momtong jireugi, dönüşümlü | Arae makki + momtong jireugi, alternating |
| 11 | Momtong an makki (içe gövde bloğu): tanışma ve kol yolu, sağ-sol | Momtong an makki (inward middle block): meet it, arm path, both sides |
| 12 | Eolgul makki (yukarı blok): tanışma ve kol yolu, sağ-sol | Eolgul makki (high block): meet it, arm path, both sides |
| 13 | Arae makki, momtong an makki, eolgul makki; her bloktan sonra momtong jireugi, bir hat boyunca | Low, inward middle and high block, each followed by a punch, along a line |
| 14 | Tekrar günü (hafta 2) | Review day (week 2) |
| 15 | Ap chagi için hazırlık: hafif dinamik esneme, denge, diz çekme | Prep for ap chagi: light dynamic stretching, balance, knee lift |
| 16 | Ap chagi tanışma: yavaş, alçak hedefle; diz yukarı, ayak topuyla it | Meet ap chagi: slow, low target; knee up, push with the ball of the foot |
| 17 | Ap chagi: iki bacak, geri çekiş ve ayağı yere kontrolle koyma | Ap chagi, both legs: retract and place the foot with control |
| 18 | Ap chagi: duran destek ayağında denge ve duruş yüksekliği | Ap chagi: supporting-leg balance and steady height |
| 19 | Ap chagi + momtong jireugi, dönüşümlü | Ap chagi + momtong jireugi, alternating |
| 20 | Blok + ap chagi + yumruk, kısa bir hat boyunca | Block + ap chagi + punch along a short line |
| 21 | Tekrar günü (hafta 3: bloklar, ap chagi) | Review day (week 3: blocks, ap chagi) |
| 22 | Temel ısınma (duruş, blok, yumruk, ap chagi), sonra Taegeuk 1 tanışma: bu ay çalışılan tekniklerden kurulu | Basics warm-up, then meet Taegeuk 1: built from this month's techniques |
| 23 | Taegeuk 1: zemin deseni (hat yapısı), yürüyerek, teknik yapmadan | Taegeuk 1: walk the floor pattern without techniques |
| 24 | Taegeuk 1: ilk bölüm, sayarak (bölüm sınırı kata sayfasındaki dökümden) | Taegeuk 1: first section, counting (boundary per the kata page) |
| 25 | Taegeuk 1: ikinci bölüm, sayarak | Taegeuk 1: second section, counting |
| 26 | Taegeuk 1: baştan sona, yavaş, sayarak | Taegeuk 1: full, slow, counting |
| 27 | Taegeuk 1: akışla; sayma bırakılabilir | Taegeuk 1: flowing; counting optional |
| 28 | Tekrar günü (hafta 4: Taegeuk 1) | Review day (week 4) |
| 29 | Temel tam sıra (duruş, blok, yumruk, ap chagi) + Taegeuk 1 | Full basics run + Taegeuk 1 |
| 30 | Temel + Taegeuk 1, sakin tempoda; ilerlemeni kaydet | Basics + Taegeuk 1, calm tempo; log your progress |

Sıralama ilkesi: önce temel (duruş, blok, vuruş), sonra poomsae (B-33). Taegeuk 1 yalnız 22. günden sonra gelir.
Program sonrası öneri (zorunluluk değil): Kukkiwon'un sekiz Taegeuk poomsae'si sırayla çalışılır, sıradaki
Taegeuk 2'dir (Ee Jang) [^wpi][^nbt]; hocan varsa onun sırasını izle.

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

Poomsae günlerinde (24-27) "her hareket için en az 10 tekrar" yerine "Öneri: bölümü (24-25) / poomsae'yi (26-27)
baştan sona en az 10 kez" yazılır (karate programındaki "Öneri: {reps};" kalıbı). Tekme günlerinde (15-20) ilk
setler alçak hedef ve yarı hızdadır.

## 4. Hareket açıklamaları (sade)

1. **Ap seogi (yürüyüş duruşu).** Ayaklar öne-arkada, normal bir yürüme adımı kadar açık; yüksek bir duruştur. Taegeuk 1'in hareketlerinin çoğu bu duruşta yapılır.[^nbc][^nbt][^wps]
2. **Ap gubi (ön duruş).** Ön diz bükük, arka bacak düz; ap seogi'den daha uzun ve alçak bir duruştur.[^wps][^nbt] Taegeuk 1'de birkaç kez kullanılır.[^nbc]
3. **Arae makki (aşağı blok).** Kol vücudun önünden aşağı süpürülür. Bazı kaynaklar ve okullar aynı tekniğe naeryeo makgi der.[^wpt][^nbc]
4. **Momtong an makki (içe gövde bloğu).** Kol dıştan başlayıp gövde hizasında içe doğru gelir.[^wpt][^nbc]
5. **Eolgul makki (yukarı blok).** Kol yüzün önünden yükselip başın üstünde biter; bazı okullarda ollyeo makgi denir.[^wpt][^nbc]
6. **Momtong jireugi.** Gövde hizasına düz yumruk. Taegeuk 1'de hem öndeki ayakla aynı taraftaki elle (bandae jireugi) hem karşı elle (baro jireugi) yapılır.[^nbc][^wpi] Karşı elin nereye çekileceğini hocanın gösterdiği gibi yap.
7. **Ap chagi.** Öne tekme: diz yukarı çekilir, ayak uzatılır, ayak topuyla (parmaklar geride) vurulur, bacak kontrolle geri çekilir. Taegeuk 1'in tekmesidir.[^wpt][^tps][^nbt][^nbc]
8. **Taegeuk 1 (Il Jang).** Kukkiwon'un sekiz Taegeuk poomsae'sinin ilki; ap seogi, ap gubi, arae makki, momtong an makki, eolgul makki, momtong jireugi ve ap chagi'den kurulur.[^wpi][^nbc][^nbt] Adım dökümü bu programda yazılmaz.

Tekrar sayısı: "en az 10" Joryu'nun B-33 tavsiyesidir, kaynaklı değildir.

## EN özet

A 30-day Kukkiwon/WT-based taekwondo program: week 1 stances (ap seogi, ap gubi) and the middle punch; week 2 the low, inward middle and high blocks (arae makki, momtong an makki, eolgul makki) combined with the punch; week 3 the front kick (ap chagi), slow and low first; week 4 the first poomsae, Taegeuk 1 (Il Jang); days 29-30 join basics and poomsae. Basics come before poomsae. At least 10 reps per movement (per leg for kicks) is a suggestion; no counter or lock. Solo only, no sparring. Don't force the stances or kicks; if something feels wrong, stop and ask your teacher. If you have a teacher, follow their line; if not, start here, from the basics.

## Denetim — 2026-11-30
- Sonuç: DÜZELTİLDİ
- [1] Taegeuk 1-8 seti, sıradaki Taegeuk 2 ✅ (Wikipedia + NBTKDA). Kuşak derecesi kaynaklarda değişiyor (8. geup / 9. geup); metne derece yazılmadı.
- [2] Taegeuk 1 ilk poomsae ✅ ("Kukkiwon'un sekiz Taegeuk'ünün ilki").
- [3] Teknik listesi ❌ eksikti → NBTKDA tablosu ve Wikipedia: eolgul (ollyeo) makki ve momtong **an** makki var. Gün 11-13 ve bölüm 4 düzeltildi; 22. gündeki "bu ayın teknikleri" artık doğru. Yumruklar bandae/baro jireugi olarak eklendi.
- [4] Ap seogi ⚠️ "kısa adım", "ağırlık iki ayağa yakın" açılmış güçlü kaynakla doğrulanamadı → "normal yürüme adımı, yüksek duruş" (Wikipedia + NBTKDA). "Poomsae'de en sık" → "Taegeuk 1'in çoğu hareketi" (NBTKDA tablosu).
- [5] Ap gubi ⚠️ "ağırlık çoğunlukla önde": kaynaklar çelişiyor (70/30 önde de var, arkada da) → çıkarıldı. Ön diz bükük, arka bacak düz, ap seogi'den uzun/alçak ✅.
- [6] Arae makki ✅ (WT de "Arae Makki" yazıyor; Kukkiwon'un yeni terminolojisi ve NBTKDA "naeryeo makgi" diyor, metne not eklendi). Momtong makki → momtong an makki.
- [7] Momtong jireugi ⚠️ "karşı el kalçaya" TKD'ye özgü açılmış kaynakta bulunamadı → çıkarıldı, "hocanın gösterdiği gibi" yazıldı. Gün 1'de "junbi seogi" → "naranhi seogi, kibon junbi" (NBTKDA tablosu).
- [8] Ap chagi ✅ diz yukarı, ayak topu, parmaklar geride (Wikipedia + taekwondopreschool); geri çekiş NBTKDA'nın "re-chamber" notuyla.
- [9] Yazım ⚠️ "ap kubi" McCune–Reischauer; WT kuralları "Ap-gubi" → ap gubi. "Makki" WT yazımıyla tutarlı, korundu.
- [10] Hareket sayısı ❌ doğrulanamadı: NBTKDA 16 sayım (alt adımlarla 20 teknik), başka okul sitesi 20; mevcut `guide_content.py` "18 hareket" diyor, kaynakla desteklenmedi. Programa sayı yazılmadı; 24-25 bölme noktası kata sayfası dökümüne bağlı kaldı. Kata sayfasının "18 hareket" ifadesi ayrıca denetlenmeli.
- Kukkiwon ve WT kök siteleri (taslağın [^kuk][^wt]) açılmadı/ilgili sayfa bulunamadı; Kukkiwon resmî tarifi yerine açılan orta/zayıf kaynaklar kullanıldı. Güvenlik ✅, B-33 ✅, telif ✅ (alıntı yok).

## Kaynaklar

[^wtr]: World Taekwondo, *Poomsae Competition Rules and Interpretation* (2024-09-30'dan itibaren geçerli), PDF, https://www.worldtaekwondo.org/att_file/documents/Poomsae%20Competition%20Rules%20and%20Interpretation%20(In%20force%20as%20of%20September%2030%202024).pdf, erişim 2026-11-30. Doğruluk kesintisi açıklamasında "Ap-gubi, Dwit-gubi, Beom-seogi", "Arae Makki", "Eolgul Makki", "Jireugi", "Chagi" yazımları; Taegeuk 4-8 yarışma listeleri. Teknik tarif vermiyor. (1, yalnız yazım için)
[^nbc]: NBTKDA, "Taegeuk Il-Jang (1) Poomsae" tablosu, PDF, https://www.nbtkda.com/s/Taegeuk-1-NBTKDA-Poomsae-Chart.pdf, erişim 2026-11-30. Her sayım için duruş ve teknik: naranhi seogi/kibon junbi, ap seogi ve ap gubi; naeryeo makgi, momtong an makgi, ollyeo makgi, bandae ve baro jireugi, ap chagi; kihap son yumrukta. (3)
[^nbt]: NBTKDA, "Taegeuk Il-Jang", https://www.nbtkda.com/taegeuk-1, erişim 2026-11-30. İlk poomsae aşaması, 8. geup; teknik listesi; ap chagi'de hazırlık-uzatma-geri çekiş notu. Ayrıca https://www.nbtkda.com/pstances: ap seogi yüksek, ap gubi alçak duruş. (3)
[^wpi]: Wikipedia, "Taegeuk Il Jang", https://en.wikipedia.org/wiki/Taegeuk_Il_Jang, erişim 2026-11-30. Kukkiwon'un sekiz formunun ilki; walking/front stance, low, inside middle, high block, middle punch, front kick. (4, NBTKDA ile destekleyici)
[^wps]: Wikipedia, "Taekwondo stances", https://en.wikipedia.org/wiki/Taekwondo_stances, erişim 2026-11-30. Ap seogi: yürüme adımı, bacaklar düz; ap gubi: ön bacak bükük, arka bacak düz, geniş ve derin. (4, destekleyici)
[^wpt]: Wikipedia, "List of taekwondo techniques", https://en.wikipedia.org/wiki/List_of_taekwondo_techniques, erişim 2026-11-30. Arae (naeryeo) makgi, an makgi, eolgul makgi tarifleri; ap chagi: diz bel hizasına, parmaklar geride, ayak uzatılır. (4, destekleyici)
[^tps]: Taekwondo Preschool (Jackie Lau), "Front Kick with Ball of the Foot", https://taekwondopreschool.com/frontkick_ball.html, erişim 2026-11-30. Diz bel hizasına, ayak topuyla vuruş, parmaklar kaldırılır. (3-4, destekleyici)

Açılamayan/kullanılmayan: kukkiwon.or.kr ve worldtaekwondo.org kök sayfaları (taslaktaki [^kuk][^wt]; ilgili teknik sayfa bulunamadı), Scribd "Technical Terminology ENG" (içerik açılmadı), blackbeltwiki walking stance (boş sayfa), JAXA TKD stances sayfası (404).
