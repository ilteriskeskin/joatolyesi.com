---
type: guide
target: app/seed.py (Program "30-day-karate-kihon": program satırı + 30 ProgramDay), app/guide_content.py#PROGRAMS["karate"] (ikincil)
discipline: karate
status: draft
---

# 30 Günlük Karate Başlangıç Programı (Shotokan temelli) — TR taslak

Biçim, bokken programıyla aynıdır (`verified/2026-11-15-30-gun-bokken-programi.md`).
Gün planı, tekrar sayıları ve süreler Joryu'nun pedagojik tasarımıdır (B-33 tavsiyesi),
teknik iddia değildir; denetim dışıdır. Sayaç ve kilit yok. Partnerli çalışma (kumite) yok.
Japonca terimler makronsuz (kihon, kiba dachi). Çerçeve: yanında hocan yoksa buradan,
temelden başla; hocan varsa onun çizgisi önceliklidir.

Teknik açıklamaların kaynağı: `app/guide_content.py` karate girişleri (daha önce fact-check'ten geçti) [^g].
Bu belgede yeni teknik iddia eklenmedi; ayrışma/riskli yerler aşağıda "[kaynak gerekli]" ile işaretli.

## 1. Program açıklaması

```python
description_tr=(
    "Bir ay boyunca her gün yapılandırılmış karate kihon çalışması (Shotokan temelli). "
    "Önce duruşlar ve yumruklar, sonra bloklar ve mae geri; son haftada ilk kata Taikyoku Shodan. "
    "Günde yaklaşık 10-20 dakika; tekrar sayıları tavsiyedir."
),
description_en=(
    "One month of daily, structured karate kihon (Shotokan-based): stances and punches first, "
    "then blocks and the front kick; the first kata, Taikyoku Shodan, in the last week. "
    "About 10-20 minutes a day; rep counts are suggestions."
),
```

## 2. WEEKS

```python
KARATE_WEEKS = [
    ("Stances and first strikes", "Duruşlar ve ilk teknikler"),         # gün 1-7
    ("Stepping and reverse punch", "Adımlı ve ters yumruk"),            # gün 8-14
    ("Blocks and front kick", "Bloklar ve mae geri"),                   # gün 15-21
    ("First kata — Taikyoku Shodan", "İlk kata — Taikyoku Shodan"),     # gün 22-28
    # Gün 29-30: "Joining: kihon and kata" / "Birleştirme: kihon ve kata"
]
```

## 3. Gün planı (30 gün)

| Gün | Odak TR | Focus EN |
|---|---|---|
| 1 | Zenkutsu dachi: duruşu kur, yavaş ağırlık aktarımı | Zenkutsu dachi: set the stance, slow weight shift |
| 2 | Gedan barai: zenkutsu dachi'de, sağ-sol | Gedan barai in zenkutsu dachi, both sides |
| 3 | Choku tsuki: yumruk ve hikite (karşı el kalçaya) | Choku tsuki: fist and hikite |
| 4 | Choku tsuki + gedan barai, dönüşümlü | Choku tsuki + gedan barai, alternating |
| 5 | Kiba dachi tanışma: duruşu kur, kısa süre sabit dur | Meet kiba dachi: set it, short holds |
| 6 | Kiba dachi'de choku tsuki; zenkutsu ile dönüşümlü | Choku tsuki in kiba dachi; alternate with zenkutsu |
| 7 | Tekrar günü (hafta 1) | Review day (week 1) |
| 8 | Zenkutsu ısınma, sonra oi tsuki tanışma | Warm-up, then meet oi tsuki |
| 9 | Oi tsuki: adım ve yumruk aynı anda bitsin (kime) | Oi tsuki: foot and fist finish together |
| 10 | Oi tsuki + gedan barai, ileri-geri hat | Oi tsuki + gedan barai along a line |
| 11 | Gyaku tsuki tanışma: ön bacak sabit, kalça döner | Meet gyaku tsuki: front leg fixed, hip turns |
| 12 | Gyaku tsuki: hikite ile birlikte, yavaştan hıza | Gyaku tsuki with hikite, slow to fast |
| 13 | Oi tsuki + gyaku tsuki, dönüşümlü | Oi tsuki + gyaku tsuki, alternating |
| 14 | Tekrar günü (hafta 2) | Review day (week 2) |
| 15 | Yumruk ısınma, sonra age uke tanışma | Punch warm-up, then meet age uke |
| 16 | Age uke: kol yolu, sağ-sol | Age uke: arm path, both sides |
| 17 | Soto uke tanışma | Meet soto uke |
| 18 | Uchi uke tanışma | Meet uchi uke |
| 19 | Gedan barai + üç blok, ardından yumruk | Gedan barai + three blocks, then a punch |
| 20 | Mae geri tanışma: diz göğse, ayak topu, hızlı çekiş | Meet mae geri: knee up, ball of foot, fast retract |
| 21 | Tekrar günü (hafta 3: bloklar, mae geri) | Review day (week 3: blocks, mae geri) |
| 22 | Kihon ısınma (yumruk, blok, mae geri), sonra Taikyoku Shodan tanışma: yalnız gedan barai ve oi tsuki'den kurulu | Kihon warm-up, then meet Taikyoku Shodan |
| 23 | Taikyoku Shodan: H şeklindeki zemin deseni (embusen), yürüyerek, teknik yapmadan | Taikyoku Shodan: the H embusen, walk it without techniques |
| 24 | Taikyoku Shodan: ilk bölüm, sayarak | Taikyoku Shodan: first section, counting |
| 25 | Taikyoku Shodan: ikinci bölüm, sayarak | Taikyoku Shodan: second section, counting |
| 26 | Taikyoku Shodan: baştan sona, yavaş, sayarak | Taikyoku Shodan: full, slow, counting |
| 27 | Taikyoku Shodan: akışla; sayma bırakılabilir | Taikyoku Shodan: flowing; counting optional |
| 28 | Tekrar günü (hafta 4: Taikyoku Shodan) | Review day (week 4) |
| 29 | Kihon tam sıra (duruş, yumruk, blok, mae geri) + Taikyoku Shodan | Full kihon run + Taikyoku Shodan |
| 30 | Kihon + Taikyoku Shodan, sakin tempoda; ilerlemeni kaydet | Kihon + Taikyoku Shodan, calm tempo; log your progress |

Sıralama ilkesi: önce temel (kihon), sonra kata (B-33). Taikyoku Shodan yalnız 22. günden sonra gelir.
Program sonrası öneri (zorunluluk değil): Heian Shodan'a geçiş [^g]; hocan varsa onun sırasını izle.

### Gün metni şablonları

```python
# Tekrar günü (day_num in 7, 14, 21, 28)
content_tr = (f"Hafta teması: {theme_tr}. Bugün tekrar günü. 5 dakika ısın (bilek, omuz, kalça, diz). "
  "Sonra bu haftanın tekniklerini 10 dakika yavaş ve bilinçli tekrar et. "
  "Yarı hız, tam dikkat. 5 dakika serbest hareketle bitir.")

# Normal gün (gün 29-30'da theme = "Birleştirme: kihon ve kata" / "Joining: kihon and kata")
content_tr = (f"Hafta teması: {theme_tr}. 5 dakika ısın (bilek, omuz, kalça, diz). "
  f"Ana çalışma: {focus_tr}. Her hareket için en az 10 tekrar önerilir; "
  "ihtiyacın kadar set yap, son set ilkinden yavaş olsun: hızdan önce doğru form. "
  "Yanında hocan varsa onun çizgisi önceliklidir; hocan yoksa buradan, temelden başla. "
  "Bitirince seansını kaydet.")
# EN: aynı yapı; "At least 10 reps per movement is a suggestion... If you have a teacher, follow their line; if not, start here, from the basics."
```

Kata günlerinde (24-27) "10 tekrar" yerine "baştan sona en az 10 geçiş" yazılır (tavsiye).

## 4. Hareket açıklamaları (guide_content.py'den, sade)

1. **Zenkutsu dachi.** Öne eğilimli duruş: ön diz bükük, arka bacak gergin, kalça öne dönük.[^g]
2. **Kiba dachi.** Binici duruşu: ayaklar paralel, dizler dışa. Kısa, rahat sürelerle başla. (Kaynakta "1 dk hedef" geçer; program bunu zorunlu yapmaz.)[^g]
3. **Gedan barai.** Aşağı süpürme blok; kataların ilk hareketidir.[^g]
4. **Choku tsuki.** Düz yumruk; karşı el kalçaya çekilir (hikite).[^g]
5. **Oi tsuki.** Adımlı yumruk; adımın basışıyla yumruk aynı anda biter (kime).[^g]
6. **Gyaku tsuki.** Ters yumruk; ön bacak sabit, arka kalça döner.[^g]
7. **Age uke / soto uke / uchi uke.** Yukarı, dıştan içe ve içten dışa bloklar.[^g] Açı/yükseklik ölçüleri (ör. "alnın bir yumruk üstü, 45°") metne alınmadı: [kaynak gerekli].
8. **Mae geri.** Öne tekme; diz göğse, ayak topuyla, çekiş vuruştan hızlı.[^g]
9. **Taikyoku Shodan.** İlk kata; yalnız gedan barai ve oi tsuki, H şeklinde embusen.[^g] Adım sırası bu belgeye alınmadı; uygulama kata sayfasındaki mevcut dökümü kullanır. Hareket sayısı (20) ve döküm: [kaynak gerekli] (fact-checker yeniden baksın; mevcut döküm 10 satırda "3 oi tsuki + kiai" ve dönüş derecelerini içeriyor).

Tekrar sayısı: "en az 10" Joryu'nun B-33 tavsiyesidir, kaynaklı değildir.

## EN özet

A 30-day Shotokan-based karate program: week 1 stances (zenkutsu, kiba) with gedan barai and choku tsuki; week 2 oi tsuki and gyaku tsuki; week 3 age/soto/uchi uke and mae geri; week 4 the first kata, Taikyoku Shodan; days 29-30 join kihon and kata. Kihon comes before kata. At least 10 reps per movement is a suggestion; no counter or lock. Solo only, no kumite. If you have a teacher, follow their line; if not, start here, from the basics.

[^g]: Kaynak: `app/guide_content.py`, "karate" girişleri (rehber ve PROGRAMS["karate"]); önceki fact-check'ten geçmiş içerik, bu taslakta yeniden özetlendi. Harici kaynak bu taslakta açılmadı; fact-checker harici doğrulama yaparsa 9. madde (Taikyoku Shodan) ve ölçüler için yapsın.
