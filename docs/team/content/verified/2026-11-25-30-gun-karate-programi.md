---
type: guide
target: app/seed.py (Program "30-day-karate-kihon": program satırı + 30 ProgramDay), app/guide_content.py#PROGRAMS["karate"] (ikincil)
discipline: karate
status: verified
---

# 30 Günlük Karate Başlangıç Programı (Shotokan temelli) — onaylı metin

> **Denetim notu (2026-11-25, fact-checker): ONAY (düzelterek).**
> Taikyoku Shodan için 20 hareket, kiai 8 ve 16 ile adım dökümü, birbirinden bağımsız
> dojo ve kulüp kaynaklarıyla doğrulandı [^stf][^mw][^nst][^sat][^ky]. Gyaku/oi tsuki, zenkutsu, gedan barai,
> soto/age uke ve mae geri JKA eğitmen el kitabıyla kontrol edildi [^jka].
> **Hata bulundu:** `guide_content.py` Taikyoku döküm satırları 7 ve 8'de yön yanlış (bkz. bölüm 5).
> Program metni bu dökümü göstermiyor, ama kata sayfası gösteriyor. Düzeltme taslağı:
> `drafts/2026-11-25-taikyoku-shodan-yon-duzeltmesi.md`.

Kaynak taslak: `docs/team/content/drafts/2026-11-25-30-gun-karate-programi.md`.
Gün planı, tekrar sayıları ve süreler Joryu'nun pedagojik tasarımıdır (B-33 tavsiyesi),
teknik iddia değildir. Sayaç ve kilit yok. Partnerli çalışma (kumite) yok.
Japonca terimler makronsuz (kihon, kiba dachi). Çerçeve: yanında hocan yoksa buradan,
temelden başla; hocan varsa onun çizgisi önceliklidir.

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
| 5 | Kiba dachi tanışma: duruşu zorlamadan kur, kısa süre sabit dur | Meet kiba dachi: set it without forcing, short holds |
| 6 | Kiba dachi'de choku tsuki; zenkutsu ile dönüşümlü | Choku tsuki in kiba dachi; alternate with zenkutsu |
| 7 | Tekrar günü (hafta 1) | Review day (week 1) |
| 8 | Zenkutsu ısınma, sonra oi tsuki tanışma | Warm-up, then meet oi tsuki |
| 9 | Oi tsuki: adım ve yumruk aynı anda bitsin (kime) | Oi tsuki: foot and fist finish together (kime) |
| 10 | Oi tsuki + gedan barai, ileri-geri hat | Oi tsuki + gedan barai along a line |
| 11 | Gyaku tsuki tanışma: duruş yerinde, kalça tam döner, arka bacak iter | Meet gyaku tsuki: stance stays, hips turn fully, back leg drives |
| 12 | Gyaku tsuki: hikite ile birlikte, yavaştan hıza | Gyaku tsuki with hikite, slow to fast |
| 13 | Oi tsuki + gyaku tsuki, dönüşümlü | Oi tsuki + gyaku tsuki, alternating |
| 14 | Tekrar günü (hafta 2) | Review day (week 2) |
| 15 | Yumruk ısınma, sonra age uke tanışma | Punch warm-up, then meet age uke |
| 16 | Age uke: kol yolu, sağ-sol | Age uke: arm path, both sides |
| 17 | Soto uke tanışma | Meet soto uke |
| 18 | Uchi uke tanışma | Meet uchi uke |
| 19 | Gedan barai + üç blok, ardından yumruk | Gedan barai + three blocks, then a punch |
| 20 | Mae geri tanışma: diz göğse, ayak topu, hızla geri çek | Meet mae geri: knee up, ball of foot, pull back quickly |
| 21 | Tekrar günü (hafta 3: bloklar, mae geri) | Review day (week 3: blocks, mae geri) |
| 22 | Kihon ısınma (yumruk, blok, mae geri), sonra Taikyoku Shodan tanışma: yalnız gedan barai ve oi tsuki'den kurulu | Kihon warm-up, then meet Taikyoku Shodan: built only from gedan barai and oi tsuki |
| 23 | Taikyoku Shodan: H (I) şeklindeki zemin deseni (embusen), yürüyerek, teknik yapmadan | Taikyoku Shodan: walk the H (I) shaped embusen without techniques |
| 24 | Taikyoku Shodan: ilk bölüm (1-8. hareketler, ilk kiai'ye kadar), sayarak | Taikyoku Shodan: first section (moves 1-8, up to the first kiai), counting |
| 25 | Taikyoku Shodan: ikinci bölüm (9-20. hareketler, 270° dönüşten sona), sayarak | Taikyoku Shodan: second section (moves 9-20, from the 270° turn to the end), counting |
| 26 | Taikyoku Shodan: baştan sona, yavaş, sayarak | Taikyoku Shodan: full, slow, counting |
| 27 | Taikyoku Shodan: akışla; sayma bırakılabilir | Taikyoku Shodan: flowing; counting optional |
| 28 | Tekrar günü (hafta 4: Taikyoku Shodan) | Review day (week 4) |
| 29 | Kihon tam sıra (duruş, yumruk, blok, mae geri) + Taikyoku Shodan | Full kihon run + Taikyoku Shodan |
| 30 | Kihon + Taikyoku Shodan, sakin tempoda; ilerlemeni kaydet | Kihon + Taikyoku Shodan, calm tempo; log your progress |

Sıralama ilkesi: önce temel (kihon), sonra kata (B-33). Taikyoku Shodan yalnız 22. günden sonra gelir.
Bölme noktası (24-25. gün) kaynaklardaki numaralandırmaya dayanır: 8. hareket ilk kiai, 9. hareket 270° dönüş [^nst][^sat][^ky].
Program sonrası öneri (zorunluluk değil): Taikyoku'yu müfredatına alan Shotokan dojolarında sıradaki
kata genellikle Heian Shodan'dır [^stf][^mw]; hocan varsa onun sırasını izle.

### Gün metni şablonları

```python
# Tekrar günü (day_num in 7, 14, 21, 28)
content_tr = (f"Hafta teması: {theme_tr}. Bugün tekrar günü. 5 dakika ısın (bilek, omuz, kalça, diz). "
  "Sonra bu haftanın tekniklerini 10 dakika yavaş ve bilinçli tekrar et. "
  "Yarı hız, tam dikkat. 5 dakika serbest hareketle bitir. "
  "Duruşları zorlama; rahatsızlık hissedersen dur ve hocana danış.")

# Normal gün (gün 29-30'da theme = "Birleştirme: kihon ve kata" / "Joining: kihon and kata")
content_tr = (f"Hafta teması: {theme_tr}. 5 dakika ısın (bilek, omuz, kalça, diz). "
  f"Ana çalışma: {focus_tr}. Her hareket için en az 10 tekrar önerilir; "
  "ihtiyacın kadar set yap, son set ilkinden yavaş olsun: hızdan önce doğru form. "
  "Duruşları zorlama; rahatsızlık hissedersen dur ve hocana danış. "
  "Yanında hocan varsa onun çizgisi önceliklidir; hocan yoksa buradan, temelden başla. "
  "Bitirince seansını kaydet.")
# EN: aynı yapı; "At least 10 reps per movement is a suggestion... Don't force the stances;
# if something feels wrong, stop and ask your teacher. If you have a teacher, follow their line;
# if not, start here, from the basics."
```

Kata günlerinde (24-27) "her hareket için en az 10 tekrar" yerine "bölümü (24-25) / katayı (26-27)
baştan sona en az 10 kez" yazılır (tavsiye).

## 4. Hareket açıklamaları (sade)

1. **Zenkutsu dachi.** Öne eğilimli duruş: ön diz bükük, arka bacak gergin, iki taban yerde; ağırlığın çoğu öndedir.[^jka]
2. **Kiba dachi.** Binici duruşu: ayaklar paralel ve geniş, ağırlık iki ayağa eşit. Diz yönü okula göre değişir (çoğu kaynakta hafif dışa).[^jka][^b37] Kısa, rahat sürelerle başla; süreyi zorlama.
3. **Gedan barai.** Aşağı blok; Taikyoku Shodan'ın ilk hareketidir.[^jka][^sat]
4. **Choku tsuki.** Düz yumruk; karşı el kalçaya sıkıca çekilir (hikite).[^jka]
5. **Oi tsuki.** Adımlı yumruk: adımla aynı taraftaki elle; adım ve yumruk birlikte biter, güç tek anda toplanır (kime).[^jka]
6. **Gyaku tsuki.** Ters yumruk: arka bacak tarafındaki elle; kalça tam döner, arka bacak iterek gerilir.[^jka]
7. **Age uke / soto uke / uchi uke.** Age uke yüze gelen saldırıya karşı yukarı blok.[^jka] Soto uke yandan başlayıp daire çizerek içe gelen orta seviye blok.[^jka] Uchi uke Shotokan'da onun karşıt yönlüsü (içten dışa) olarak anılır; bazı stillerde iki ad ters kullanılır, hocan varsa onun adlandırmasını izle.[^wsu]
8. **Mae geri.** Öne tekme: diz göğse çekilir, ayak topuyla vurulur, bacak hızla geri çekilir.[^jka]
9. **Taikyoku Shodan.** Birçok Shotokan dojosunda ilk öğretilen kata: yalnız gedan barai ve oi tsuki, 20 hareket, iki kiai (8 ve 16. hareketler), H (I) şeklinde embusen.[^stf][^mw][^nst][^sat][^ky] Adım dökümü bu programda yazılmaz; uygulama kata sayfasındaki dökümü kullanır (bölüm 5'teki düzeltme yapıldıktan sonra).

Tekrar sayısı: "en az 10" Joryu'nun B-33 tavsiyesidir, kaynaklı değildir.

## EN özet

A 30-day Shotokan-based karate program: week 1 stances (zenkutsu, kiba) with gedan barai and choku tsuki; week 2 oi tsuki and gyaku tsuki; week 3 age/soto/uchi uke and mae geri; week 4 the first kata, Taikyoku Shodan (20 moves, only low block and stepping punch); days 29-30 join kihon and kata. Kihon comes before kata. At least 10 reps per movement is a suggestion; no counter or lock. Solo only, no kumite. Don't force the stances; if something feels wrong, stop and ask your teacher. If you have a teacher, follow their line; if not, start here, from the basics.

## 5. Kod için düzeltme (guide_content.py, Taikyoku Shodan `steps`)

Mevcut satır 7 "270° dön (batı)" ve satır 8 "180° (doğu)" yanlış. Kuzeye bakan başlangıçta
8. hareketten sonra sola 270° dönüş doğuya bakar, ardından 180° dönüş batıya [^sat]. Mevcut
haliyle satır 9 ("Sola 90° (güney)") kendi içinde de tutarsız (doğudan sola 90° kuzeydir).
Doğrusu: satır 7 "270° dön (doğu)", satır 8 "180° (batı)" (EN: east / west). Diğer satırlar,
20 hareket ve kiai yerleri kaynaklarla uyumlu [^sat][^ky][^nst].

## Denetim — 2026-11-25
- Sonuç: DÜZELTİLDİ (ONAY, düzelterek)
- Taikyoku Shodan 20 hareket ✅ (Stanford JKA kulübü, Martial Way, Northstowe, karateyon; Wikipedia destekleyici)
- Kiai 8 ve 16, 9 ve 17. hareketler 270° ✅ (Northstowe, Satori Dojo, karateyon). 24-25. gün bölme noktası tanımlandı (1-8 / 9-20).
- guide_content döküm satır 7-8 yönleri ❌ → düzeltme taslağı açıldı. Satır 1-6, 9-10 ✅.
- Embusen: site "H" diyor, kaynakların bir kısmı "I" diyor (aynı desen) → "H (I)" yazıldı.
- Taikyoku → Heian Shodan sırası ✅ (Stanford kyu tablosu, Martial Way). Taikyoku JKA'nın 26 katası arasında değil [^mw]; "ilk kata" → "birçok Shotokan dojosunda ilk öğretilen".
- Gyaku tsuki ⚠️ "ön bacak sabit, arka kalça döner" JKA'da yok → "kalça tam döner, arka bacak iter" (JKA).
- Oi tsuki "aynı anda biter (kime)" ✅ JKA (el-ayak eşzamanlılığı, kime = odak).
- Zenkutsu ⚠️ "kalça öne dönük" kaynaksız (gedan barai hanmi'dir) → çıkarıldı.
- Gedan barai ⚠️ "kataların ilk hareketi" aşırı genelleme → "Taikyoku Shodan'ın ilk hareketi".
- Mae geri ⚠️ "çekiş vuruştan hızlı": JKA yalnız 3:7 oranı veriyor, yorumu belirsiz → "hızla geri çekilir".
- Uchi uke ⚠️ yönü için güçlü kaynak yok, stiller arası çelişki var → çelişki metne yazıldı.
- Kiba dachi ✅ "1 dk" hedefi programda yok; "zorlama" eklendi. Diz yönü çelişkisi (2026-11-13 kaydı) yazıldı.
- Age uke açı/yükseklik ölçüleri ("bir yumruk üstü, 45°") metne alınmadı, alınmayacak.
- Güvenlik ✅ iki şablona "zorlama; rahatsızlık olursa dur, hocana danış" eklendi; sağlık tavsiyesi yok.
- B-33 ✅ ≥10 tekrar tavsiye, önce kihon, sayaç/kilit yok, "hocan yoksa buradan, temelden başla"; "hocaya gerek yok" vaadi yok.
- Telif ✅ alıntı yok. Kalan "[kaynak gerekli]" işareti yok.

## Kaynaklar

[^jka]: JKA, *Technical Manual – Instructor* (1. kademe), PDF, https://karate.sites.yale.edu/sites/default/files/files/tech_manual_instructor.pdf, erişim 2026-11-25. Zenkutsu (ön diz tam bükük, arka bacak gergin, 6:4), kiba (5:5), gyaku zuki (arka bacak tarafındaki el, kalça tam döner, arka bacak itilir), oi zuki ve genel ilke (el-ayak eşzamanlı, kime), choku zuki (karşı el sıkıca çekilir), gedan barai, jodan age uke, soto uke (yandan daire çizerek), mae geri (diz göğse, ayak topu, geri çekiş). (1-2)
[^stf]: JKA Shotokan Karate of Stanford, "Kata", https://karate.groups.stanford.edu/resources/kata, erişim 2026-11-25. Taikyoku Shodan 20 hareket, 8. kyu; Heian Shodan 7. kyu. (3)
[^mw]: The Martial Way, "Taikyoku Sho-dan", https://themartialway.com.au/?p=3901, erişim 2026-11-25. 20 hareket; Heian Shodan'dan önce öğretilmek üzere tasarlandı; Shotokan'ın 26 katası arasında sayılmaz. (3)
[^nst]: Northstowe Karate, "Basic Shotokan Kata", https://www.northstowekarate.com/kata/heian/, erişim 2026-11-25. 20 hareket, kiai 8 ve 16, 270° dönüşler 9 ve 17. (3)
[^sat]: Satori Dojo, "Understanding Kata Applications" (Taikyoku bölümü), PDF, https://satori-dojo.com/wp-content/resources/karate/Kata-Taikyoku-to-Machine-Gun.pdf, erişim 2026-11-25. Pusula yönleriyle 20 hareketlik döküm (9: sola 270° → doğu, 11: 180° → batı, 13: sola 90° → güney, 17: sola 270° → batı). Cuong Nhu kaynağı, kökeni Shotokan olarak belirtiyor. (3)
[^ky]: KarateYon, "Taikyoku Shodan Shotokan", http://karateyon.blogspot.com/2010/11/taikyoku-shodan.html, erişim 2026-11-25. Göreli yönlerle 20 hareket, kiai 8 ve 16. (4, destekleyici)
[^wsu]: Wikipedia, "Soto uke", https://en.wikipedia.org/wiki/Soto_uke, erişim 2026-11-25. Shotokan'da soto uke dıştan, uchi uke içten; Wado-ryu gibi stillerde adlar ters. (4, JKA soto tarifiyle birlikte destekleyici)
[^b37]: content/verified/2026-11-13-b37-ilk-5-sayfa.md, kiba dachi bölümü (Martial Way, Flash Mavi, MIT kaynakları; diz yönü çelişkisi).

Açılamayan/kullanılmayan: blackbeltwiki.com/?p=3033 (boş sayfa), iainabernethy.com/node/1788 (içerik yok), tenchikenpo.org/taiksho.html (Ten Chi Kenpo, başlangıçta kiba dachi farkı; Shotokan dışı, kullanılmadı), Hickey Karate Center PDF (Kwanmudo, yön bilgisi yok; yalnız "I" desen adı için bakıldı).

## EN uygulama denetimi 2026-11-27
- Sonuç: ONAY (düzelterek, yalnız dil). B-41b `app/seed.py` + `app/i18n/strings.py` diff'i bu belgeyle karşılaştırıldı.
- TR: açıklama, WEEKS, 30 gün odağı, iki şablon ve kata günü (24-27) tekrar ifadesi belgeyle birebir ✅.
- EN: developer'ın yazdığı tekrar günü şablonu ve normal gün şablonu TR'nin anlamca karşılığı; yeni teknik iddia yok ✅. Gün 29-30 teması "Joining: kihon and kata" ✅.
- Dil düzeltmesi: "{reps} önerilir" / "{reps} is a suggestion" kata günlerinde bozuk cümle kuruyor ("Katayı ... önerilir", "The kata ... is a suggestion") → "Öneri: {reps};" / "Suggested: {reps};" (anlam değişmez).
- Yeni UI metinleri (program_for_whom_karate, program_next_kata_link_karate, guide_program_short_link_karate; TR+EN) bokken kalıbıyla tutarlı, B-33 çerçevesine uygun ("hocan önce gelir", tavsiye bağlamaz), teknik iddia yok ✅.
- Kata sayfası Taikyoku yön düzeltmesi (bölüm 5) `guide_content.py`'de uygulanmış ✅.
