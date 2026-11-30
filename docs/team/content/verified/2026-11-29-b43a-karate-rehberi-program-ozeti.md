---
type: guide
target: app/guide_content.py#PROGRAMS["karate"]
discipline: karate
status: verified
---

# B-43a: Karate rehberi program özeti (PROGRAMS["karate"]) — onaylı metin

Kaynak taslak: `docs/team/content/drafts/2026-11-29-b43a-karate-rehberi-program-ozeti.md`.
Dayanak: `content/verified/2026-11-25-30-gun-karate-programi.md` (onaylı belge). Yeni teknik iddia yok.
Tekrar sayısı ve süreler Joryu'nun B-33 tavsiyesidir, kaynaklı değildir. Japonca terimler makronsuz.

## TR (`"tr"`, 4 satır)

1. 1. hafta (1-7. gün): duruşlar ve ilk teknikler: zenkutsu dachi, gedan barai, choku tsuki, kiba dachi. Günde yaklaşık 10-20 dk; tekrar sayıları tavsiyedir
2. 2-3. hafta (8-21. gün): önce adımlı ve ters yumruk (oi tsuki, gyaku tsuki), sonra bloklar (age uke, soto uke, uchi uke) ve mae geri. Her hareket için en az 10 tekrar önerilir
3. 4. hafta (22-28. gün): programın ilk katası Taikyoku Shodan; kihon ısınmasından sonra önce yürüyerek, sonra bölüm bölüm, sonra baştan sona. 29-30. gün: kihon ve kata birleşir
4. Her 7. gün tekrar günüdür. Duruşları zorlama (kiba dachi'de kısa, rahat sürelerle başla); rahatsızlık hissedersen dur ve hocana danış. Program sonrası: Taikyoku'yu öğreten Shotokan dojolarında sıradaki kata genellikle Heian Shodan'dır; hocan varsa onun sırasını izle

## EN (`"en"`, 4 satır)

1. Week 1 (days 1-7): stances and first techniques: zenkutsu dachi, gedan barai, choku tsuki, kiba dachi. About 10-20 minutes a day; rep counts are suggestions
2. Weeks 2-3 (days 8-21): stepping and reverse punch (oi tsuki, gyaku tsuki), then blocks (age uke, soto uke, uchi uke) and mae geri. At least 10 reps per movement is a suggestion
3. Week 4 (days 22-28): the program's first kata, Taikyoku Shodan: after a kihon warm-up, walk it first, then by section, then start to finish. Days 29-30: join kihon and kata
4. Every 7th day is a review day. Don't force the stances (short, comfortable holds in kiba dachi); if something feels wrong, stop and ask your teacher. After the program: in Shotokan dojos that teach Taikyoku, the next kata is usually Heian Shodan; if you have a teacher, follow their order

## Developer notu

- EN 4 satır kalır; TR ile satır satır eşleşir. 4. satır kısaltılmaz: güvenlik/hoca cümlesi ("Don't force... ask your teacher") iki dilde de zorunlu. Kısaltma gerekirse yalnız Heian cümlesi, iki dilden birlikte çıkarılabilir.
- "aşağıdaki adımlar" göndermesi geri eklenmez (onaylı belge bölüm 4 madde 9: program metninde adım dökümü yok).
- Kaynak dipnotları: onaylı belgedeki [^jka], [^stf], [^mw] (Heian Shodan sırası: [^stf][^mw]).

## Denetim — 2026-11-29
- Sonuç: DÜZELTİLDİ (ONAY, düzelterek)
- TR 1 ✅ bölüm 1 description_tr ve gün 1-7 ile birebir.
- TR 2 ✅ WEEKS 2-3, gün 8-21 ve normal gün şablonu ("en az 10 tekrar önerilir") ile birebir.
- TR 3 ✅ gün 22 (kihon ısınma), 23 (yürüyerek), 24-25 (bölüm), 26 (baştan sona), 29-30 (birleştirme). ⚠️ "ilk kata" → "programın ilk katası": 2026-11-25 denetimi Taikyoku'nun genel olarak "ilk kata" diye sunulmasını düzeltmişti (JKA'nın 26 katası arasında değil); program bağlamı açık yazıldı. EN aynı şekilde.
- TR 4 ✅ tekrar günleri 7/14/21/28, bölüm 4 madde 2 ("süreyi zorlama"), şablondaki güvenlik cümlesi, "Program sonrası öneri" ([^stf][^mw], 2026-11-25'te açılıp doğrulandı). Kiba dachi süre hedefi yok ✅.
- EN 3 ⚠️ TR'deki "kihon ısınmasından sonra" EN'de yoktu → "after a kihon warm-up" eklendi.
- EN 1, 2, 4 ✅ TR'nin anlamca karşılığı; EN ifadeleri onaylı belgenin EN özeti ve şablonlarıyla aynı.
- Çıkarılanlar ✅ "Taikyoku 1-4. hafta", "kiba 1 dk", "her ay bir Heian", "esneklik 10 dk", "20'şer/10'ar" onaylı belgeyle çelişiyor veya dayanaksız; doğru çıkarıldı. Heian ilerleme hızı ve esneklik süresi kaynaksız, metne girmedi; araştırma listesine eklenmesine gerek yok (içerik iddiası değil, tasarım tercihi).
- EN 3→4 satır kararı ✅ uygun: TR ile eşleşiyor ve güvenlik/hoca çerçevesini EN'de de taşıyor.
- Yeni dış kaynak getirilmedi; tüm teknik içerik 2026-11-25 onaylı belgesinden. Telif ✅ alıntı yok. Sağlık tavsiyesi yok ✅.
