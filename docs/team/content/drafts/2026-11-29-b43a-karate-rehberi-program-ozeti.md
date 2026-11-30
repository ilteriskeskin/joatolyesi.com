---
type: guide
target: app/guide_content.py#PROGRAMS["karate"]
discipline: karate
status: draft
---

# B-43a: Karate rehberi program özeti (PROGRAMS["karate"]) düzeltmesi

Onaylı kaynak: `content/verified/2026-11-25-30-gun-karate-programi.md` (bundan sonra "onaylı belge"). Aşağıdaki yeni metin yalnız o belgedeki bilgilere dayanır; yeni teknik iddia yok. Tekrar sayısı ve süreler Joryu'nun B-33 pedagojik tavsiyesidir, kaynaklı değildir (onaylı belge, "Tekrar sayısı" notu). Japonca terimler makronsuz.

## Çelişkiler (özet)

- "Taikyoku 1-4. hafta" -> onaylıda Taikyoku son haftada (22-28. gün), önce kihon (bölüm 3, "Sıralama ilkesi").
- "Kiba dachi 1 dk hedef" -> onaylıda süre hedefi yok, "zorlama" (denetim: "'1 dk' hedefi programda yok").
- "Her ay bir Heian" ve "esneklik 10 dk" -> onaylı belgede dayanağı yok, çıkarıldı.
- "20'şer / 10'ar" tekrar -> onaylıda "her hareket için en az 10 tekrar önerilir".

## TR (`"tr"`, 4 satır)

| # | Eski | Yeni | Dayanak (onaylı belge) |
|---|---|---|---|
| 1 | Her gün 15 dk kihon: zenkutsu'da oi/gyaku tsuki 20'şer, age/soto/gedan blok 10'ar, mae geri 20 | 1. hafta (1-7. gün): duruşlar ve ilk teknikler: zenkutsu dachi, gedan barai, choku tsuki, kiba dachi. Günde yaklaşık 10-20 dk; tekrar sayıları tavsiyedir | Bölüm 1 (description_tr: "günde yaklaşık 10-20 dakika; tekrar sayıları tavsiyedir"); bölüm 3 gün 1-7 |
| 2 | 1-4. hafta: Taikyoku Shodan'ı say-adımla ezberle (aşağıdaki adımlar) | 2-3. hafta (8-21. gün): önce adımlı ve ters yumruk (oi tsuki, gyaku tsuki), sonra bloklar (age uke, soto uke, uchi uke) ve mae geri. Her hareket için en az 10 tekrar önerilir | Bölüm 2 (WEEKS 2-3); bölüm 3 gün 8-21; bölüm 3 normal gün şablonu ("en az 10 tekrar önerilir") |
| 3 | 5. haftadan sonra: her ay bir Heian katası; eskiler haftada bir tekrar | 4. hafta (22-28. gün): ilk kata Taikyoku Shodan; kihon ısınmasından sonra önce yürüyerek, sonra bölüm bölüm, sonra baştan sona. 29-30. gün: kihon ve kata birleşir | Bölüm 2 (WEEKS 4, "gün 29-30"); bölüm 3 gün 22-30 ve "Sıralama ilkesi" |
| 4 | Haftada 1: kiba dachi sabit duruş (1 dk hedef) + esneklik 10 dk | Her 7. gün tekrar günüdür. Duruşları zorlama (kiba dachi'de kısa, rahat sürelerle başla); rahatsızlık hissedersen dur ve hocana danış. Program sonrası: Taikyoku'yu öğreten Shotokan dojolarında sıradaki kata genellikle Heian Shodan'dır; hocan varsa onun sırasını izle | Bölüm 3 gün 7/14/21/28 ve tekrar günü şablonu; bölüm 4 madde 2 ("süreyi zorlama"); "Program sonrası öneri" satırı; denetim: kiba dachi "1 dk" hedefi yok |

## EN (`"en"`, 3 satır -> 4 satır, TR ile aynı yapı)

| # | Eski | Yeni | Dayanak |
|---|---|---|---|
| 1 | Daily 15 min kihon: punches, blocks and front kicks in stance | Week 1 (days 1-7): stances and first techniques: zenkutsu dachi, gedan barai, choku tsuki, kiba dachi. About 10-20 minutes a day; rep counts are suggestions | Bölüm 1 (description_en); bölüm 3 gün 1-7 |
| 2 | Weeks 1-4: memorise Taikyoku Shodan step by step | Weeks 2-3 (days 8-21): stepping and reverse punch (oi tsuki, gyaku tsuki), then blocks (age uke, soto uke, uchi uke) and mae geri. At least 10 reps per movement is a suggestion | Bölüm 2 (WEEKS 2-3); bölüm 3 gün 8-21; EN özet ("At least 10 reps per movement is a suggestion") |
| 3 | Week 5+: one Heian kata per month, older ones weekly | Week 4 (days 22-28): the first kata, Taikyoku Shodan: walk it first, then by section, then start to finish. Days 29-30: join kihon and kata | Bölüm 2 (WEEKS 4); bölüm 3 gün 22-30 |
| 4 | (yok) | Every 7th day is a review day. Don't force the stances (short, comfortable holds in kiba dachi); if something feels wrong, stop and ask your teacher. After the program: in Shotokan dojos that teach Taikyoku, the next kata is usually Heian Shodan; if you have a teacher, follow their order | Bölüm 3 şablonlar (EN: "Don't force the stances..."); bölüm 4 madde 2; "Program sonrası öneri" |

## Notlar

- EN satır sayısı 3'ten 4'e çıkar; diğer branşlarda EN, TR'den kısa olabiliyor, ama 4. satır güvenlik/hoca çerçevesini taşıdığı için eklendi. Developer kısaltmak isterse 4. satırın ilk iki cümlesini bırakabilir.
- "aşağıdaki adımlar" göndermesi kaldırıldı: onaylı belge program metninde adım dökümü yazılmamasını söyler (bölüm 4 madde 9); döküm kata sayfasındadır.
- Kaynak dipnotları için onaylı belgedeki [^jka], [^stf], [^mw] geçerlidir (Heian Shodan sırası: [^stf][^mw]); bu taslak onlara ek kaynak getirmez.
- Doğrulanamayan/eklenmeyen: Heian katalarının ayda bir ilerleme hızı, esneklik süresi (onaylı belgede yok; istenirse TODO.md §3b'ye).

## Denetim — 2026-11-29
- Sonuç: DÜZELTİLDİ. Nihai metin: `content/verified/2026-11-29-b43a-karate-rehberi-program-ozeti.md` (iki küçük düzeltme: "programın ilk katası"; EN 3'e "after a kihon warm-up"). EN 4 satır onaylı.
