---
type: kata
target: app/kata_content.py (B-40 şablonu; slug'a göre)
discipline: karate
status: verified
source_draft: docs/team/content/drafts/2026-11-21-b37-ikinci-parti.md
---

# B-37 ikinci parti: onaylı metinler (2026-11-21)

Bu dosyada yalnız onaylı metin var. Koda aynen girer: `CONTENT[slug][lang] = {title, meta, nedir, adimlar, sik_hatalar, ilgili}`. Taslaktaki "Bu hafta çalış" kutuları program tavsiyesidir, denetlenmedi ve buraya alınmadı. Kata sayfalarındaki `adimlar` alanı program önerisidir; içindeki olgusal parçalar kaynaklıdır. Yazım makronsuz Hepburn.

## Karar tablosu

| Slug | Karar | Özet |
|---|---|---|
| karate-gyaku-tsuki | ONAY (düzeltilmiş) | JKA eğitmen el kitabı (1. kademe) bulundu, temel tarif onunla doğrulandı. Abernethy sayfası açıldı ama boş; ona dayanan her şey çıkarıldı (ekol farkı paragrafı, "gövdeyi öne yatırmak", arka topuk). Baş yüksekliği, merkez hat, kiai yalnız Martial Way'de, çıkarıldı. |
| karate-shuto-uchi | ONAY (düzeltilmiş) | El şekli, yüzey, hedefler JKA ile doğrulandı. "İçten el kılıcı" (işaret parmağı kenarı) JKA'da ayrı teknik (haito), çıkarıldı. Tate/yoko yayları shuto'ya özgü değil, mastoid/kaburga/köprücük tek zayıf kaynak, "Okinava" atfı yanlış (Wikipedia Japon sanatları diyor), ekol farkı paragrafı ve Donahue maddesi çıkarıldı. |
| karate-heian-sandan | ONAY (düzeltilmiş) | 20 hareket JKA ile doğrulandı. Kiai André Bertel (Shotokan 8. dan) ile çapraz doğrulandı. Yalnız Martial Way'e dayanan teknikler, duruş listesi, bağlı adımlar, yavaş adım, "dönüşlü teknikler" çıkarıldı. Itosu tarihi çelişiyor (1880'ler / ~1904), tarih çıkarıldı. Kyohan gerekçesi yanlış özetlenmişti, çıkarıldı. |
| karate-tekki-shodan | ONAY (düzeltilmiş) | 29 hareket ve "eski adı Naihanchi" JKA ile doğrulandı. Kosa ashi, haiwan nagashi uke, kagi/morote zuki, baş çevirmeleri, kalça titreşimi yalnız Martial Way'de, çıkarıldı. "Dar alan" hiçbir kaynakta yok. Ekol farkları (2. kyu, sağdan başlama, naihanchi dachi) ve Itosu/Matsumura rivayeti yalnız Wikipedia'da, çıkarıldı. |
| karate-jion | ONAY (düzeltilmiş) | 47 hareket ve karakter tarifi JKA ile doğrulandı. Matsumura, Itosu, 1930-40 değişikliği, Shito-ryu farkı, teknik listesi ve açılış duruşu tek kaynakta, çıkarıldı. "Heian ve Tekki parçalarından oluşur" Kanzenki'yle yön olarak çelişiyor, "Heian ile ortak özellik taşır" olarak düzeltildi. |

---

## 1. karate-gyaku-tsuki

### TR

**title:** Gyaku tsuki (ters yumruk) nedir, nasıl yapılır?

**meta:** Gyaku tsuki, karatede ön bacağın karşı yanındaki elle atılan ters yumruktur. Kalça dönüşü, hikite ve sık yapılan hataları adım adım öğren.

**nedir**
Gyaku tsuki ("gyaku zuki" diye de yazılır) karatenin ters yumruğudur. Zenkutsu dachi'de, öndeki bacağın karşı yanındaki elle, yani arka bacakla aynı yandaki elle atılan düz yumruktur. Ön bacakla aynı yandaki elle atılan oi tsuki'den bu yönüyle ayrılır.[^jka][^wkts][^wkg] Shotokan'da gücün ana kaynağı kalça dönüşüdür. Temas anında arka bacak da yere itilerek vuruşa katılır.[^jka][^mw][^wkts]

Hikite elinin nerede biteceği okula göre değişir. JKA el kitabı kalçanın yanını tarif eder, bazı dojolar yüzen kaburgaların hemen üstünü öğretir. Ekoller arasında kalçadan koltuk altına kadar değişebilir. Okulunun tarifini hocana sor.[^jka][^gkr][^wkts]

**adimlar**
1. Zenkutsu dachi'de dur. Duruşun ayrıntısı için `karate-zenkutsu-dachi`.[^jka][^mw]
2. Yumruk atacak el kalçada, avuç içi yukarı bakarak beklesin.[^jka][^mw][^wkts]
3. Öndeki eli geri çekerken (hikite) kalçayı hızla çevir ve yumruğu düz bir hatta ileri sür.[^jka][^mw][^kbj]
4. Kalçayı döndürürken yere paralel tut. Üst gövde bükülmesin, dik kalsın.[^jka]
5. Yumruk hedefe varmadan hemen önce avuç aşağı dönsün.[^mw][^wkts]
6. Temas anında arka bacağı yere it ve bedeni bir an ger.[^jka][^mw][^wkts]

**sik_hatalar**
- Kalçayı döndürürken eğmek ya da üst gövdeyi bükmek.[^jka]
- Yumruğu avuç aşağı döndürmeden temas etmek.[^mw][^wkts]
- Hikite eline az dikkat etmek. Geri çeken el de yumruk kadar çalışılmalı.[^wkts][^kbj]
- Temasta bedeni germemek, arka bacağı itmemek.[^jka][^mw][^wkts]

**ilgili:** `karate-oi-tsuki`, `karate-choku-tsuki`, `karate-zenkutsu-dachi`

### EN

**title:** Gyaku tsuki (reverse punch): what it is and how to do it

**meta:** Gyaku tsuki is karate's reverse punch, thrown with the hand opposite the front leg. Learn hip rotation, hikite and common mistakes.

**nedir**
Gyaku tsuki (also spelled gyaku zuki) is karate's reverse punch: a straight punch from zenkutsu dachi thrown with the hand opposite the front leg, i.e. on the same side as the rear leg. Oi tsuki, by contrast, uses the same-side hand.[^jka][^wkts][^wkg] In Shotokan the hips are the main power source, and the rear leg pushes into the floor at contact.[^jka][^mw][^wkts]

Where the pulling hand (hikite) finishes depends on the school: the JKA manual places it at the side of the hip, some dojos teach just above the floating ribs, and styles range from hip to armpit height. Follow your instructor.[^jka][^gkr][^wkts]

**adimlar**
1. Stand in zenkutsu dachi (see zenkutsu dachi).[^jka][^mw]
2. Keep the punching fist at the hip, palm up.[^jka][^mw][^wkts]
3. Pull the lead hand back (hikite) as you turn the hips quickly and drive the punch out in a straight line.[^jka][^mw][^kbj]
4. Keep the hips level as they turn; the upper body stays upright, not twisted.[^jka]
5. Turn the fist palm-down just before it reaches the target.[^mw][^wkts]
6. At contact, push the rear leg into the floor and tense the body for an instant.[^jka][^mw][^wkts]

**sik_hatalar**
- Tilting the hips or twisting the upper body during the rotation.[^jka]
- Landing the punch without turning the fist palm-down.[^mw][^wkts]
- Neglecting the pulling hand; it deserves as much attention as the punch.[^wkts][^kbj]
- No tension and no rear-leg push at contact.[^jka][^mw][^wkts]

**ilgili:** oi tsuki, choku tsuki, zenkutsu dachi

---

## 2. karate-shuto-uchi

### TR

**title:** Shuto uchi (el kılıcı vuruşu) nedir, nasıl yapılır?

**meta:** Shuto uchi, karatede elin serçe parmağı kenarıyla atılan el kılıcı vuruşudur. El şekli, vuruş yüzeyi, hedefler ve sık hataları öğren.

**nedir**
Shuto uchi ("el kılıcı vuruşu", İngilizcede knifehand strike) karatede elin dış kenarıyla, yani serçe parmağı tarafındaki kenarla yapılan vuruştur.[^jka][^wkk] JKA el kitabı onu süpürür gibi giden bir vuruş olarak tarif eder. Stanford karate kaynağı da shuto uchi'yi dairesel (mawashi) vuruşlar arasında sayar.[^jka][^stk] Aynı el şekli blokta da kullanılır (shuto uke).[^jka][^stk]

**adimlar**
1. El şeklini kur: dört parmak birbirine sıkıca bitişik, başparmak bükülüp avucun iç tarafına bastırılmış, bilek sıkı.[^jka]
2. Elin serçe parmağı tarafındaki kenarıyla, süpürür gibi bir hareketle vur.[^jka][^wkk][^stk]
3. Hedefi bil. Kaynaklarda boynun yanı, şakak ve kollar ortak hedefler olarak geçer.[^jka][^wkk]
4. Partnerle çalışırken hedefi işaretle, tam güçle vurma. Kontrolü hiç bırakma.[^stk]

**sik_hatalar**
- El kenarı yerine parmak uçlarıyla ya da avuçla temas etmek.[^jka][^wkk]
- Parmakları aralık, başparmağı gevşek bırakıp el şeklini bozmak.[^jka]
- Partnerle çalışırken kontrolü bırakmak.[^stk]

**ilgili:** `karate-shuto-uke`, `karate-kokutsu-dachi`, `karate-uraken-uchi`, `karate-nukite`

### EN

**title:** Shuto uchi (knifehand strike): what it is and how to do it

**meta:** Shuto uchi is karate's knifehand strike, delivered with the little-finger edge of the hand. Learn hand shape, striking surface, targets and mistakes.

**nedir**
Shuto uchi is the karate knifehand strike, delivered with the outer, little-finger edge of the hand.[^jka][^wkk] The JKA manual describes it as a sweeping strike, and Stanford's karate resource lists it among the circular (mawashi) strikes.[^jka][^stk] The same hand shape is also used to block (shuto uke).[^jka][^stk]

**adimlar**
1. Form the hand: four fingers pressed tightly together, thumb bent and pressed against the palm, wrist firm.[^jka]
2. Strike with the little-finger edge in a sweeping motion.[^jka][^wkk][^stk]
3. Know the targets: sources agree on the side of the neck, the temple and the arms.[^jka][^wkk]
4. With a partner, mark the target and never strike at full force. Keep control at all times.[^stk]

**sik_hatalar**
- Making contact with the fingertips or the palm instead of the hand edge.[^jka][^wkk]
- Spread fingers or a loose thumb that break the hand shape.[^jka]
- Losing control with a training partner.[^stk]

**ilgili:** shuto uke, kokutsu dachi, uraken uchi, nukite

---

## 3. karate-heian-sandan

### TR

**title:** Heian Sandan nedir, nasıl çalışılır?

**meta:** Heian Sandan, Shotokan'ın 20 hareketli üçüncü Heian katasıdır. İlk kiba dachi ve fumikomi, kiai noktaları, kısa tarih ve çalışma önerisi.

**nedir**
Heian Sandan, Shotokan'daki beş Heian katasının üçüncüsüdür. Adı "barışçıl zihin, üçüncü seviye" diye çevrilir.[^stf][^mw3][^kan] JKA el kitabı ve kulüp kaynakları kataya 20 hareket verir. Martial Way'in adım dökümü 21'e kadar numaralıdır, yani sayım şekline göre rakam bir oynayabilir.[^jka][^stf][^ber][^mw3] Seride kiba dachi'nin ve fumikomi'nin (basarak adım) ilk görüldüğü kata olarak anılır.[^mw3][^kan]

Öne çıkan teknikler: morote uke, nukite, tettsui (kentsui) uchi, empi, uraken ve fumikomi.[^mw3][^ber] Katada iki kiai vardır; André Bertel'in 20'lik sayımında 10. ve 20. hareketlerdedir.[^ber][^mw3]

Kısa tarih: Heian katalarının eski adı Pinan'dır. Pinan katalarını Yasutsune Itosu düzenlemiştir. Bunları sıfırdan mı yarattığı, yoksa Channan gibi daha eski bir katadan mı türettiği belli değildir.[^jka][^kan][^wkp][^mw3] Funakoshi adı "Heian" olarak değiştirdi ve ilk iki katanın sırasını değiştirdi: Pinan Nidan Shotokan'da Heian Shodan oldu, Pinan Shodan ise Heian Nidan. Sandan iki adlandırmada da üçüncüdür.[^kan][^mw3][^wkp]

Bu sayfa Shotokan sürümünü anlatır. Başka ekolden geliyorsan hocanın tarifini izle.

**adimlar** (program önerisi)
1. Heian Shodan ve Nidan'ı oturtmadan başlama. Sandan seride onlardan sonra gelir.[^kan][^stf]
2. Bu hafta yalnız kiba dachi'ye geçişleri çalış, bkz. `karate-kiba-dachi`.

**sik_hatalar**
- Kiba dachi'de dizlerin içe çökmesi.[^ibkd]
- Kiba dachi'de ayak uçlarının dışa açılması.[^ibkd]

**ilgili:** `karate-heian-nidan`, `karate-heian-yondan`, `karate-kiba-dachi`, `karate-heian-shodan`

### EN

**title:** Heian Sandan: what it is and how to practise it

**meta:** Heian Sandan is the third Shotokan Heian kata, 20 moves. First horse stance and stamping step, kiai points, short history and practice tips.

**nedir**
Heian Sandan is the third of the five Shotokan Heian kata; the name is translated "peaceful mind, third level".[^stf][^mw3][^kan] The JKA manual and club sources give it 20 moves; the Martial Way breakdown numbers 21 steps, so the count can differ by one.[^jka][^stf][^ber][^mw3] It is described as the first kata in the series with kiba dachi and fumikomi (stamping step).[^mw3][^kan]

Key techniques: morote uke, nukite, tettsui (kentsui) uchi, empi, uraken and fumikomi.[^mw3][^ber] There are two kiai; in André Bertel's 20-move count they fall on moves 10 and 20.[^ber][^mw3]

Short history: the Heian kata were originally called Pinan and were arranged by Yasutsune Itosu; whether he created them or derived them from an older kata such as Channan is unclear.[^jka][^kan][^wkp][^mw3] Funakoshi renamed them Heian and swapped the first two: Pinan Nidan became Heian Shodan and Pinan Shodan became Heian Nidan. Sandan is third under both names.[^kan][^mw3][^wkp]

This page describes the Shotokan version. If you train in another style, follow your instructor.

**adimlar** (practice suggestions)
1. Learn Heian Shodan and Nidan first; Sandan comes after them in the series.[^kan][^stf]
2. This week, drill only the transitions into kiba dachi (see kiba dachi).

**sik_hatalar**
- Knees collapsing inward in kiba dachi.[^ibkd]
- Feet turning out in kiba dachi.[^ibkd]

**ilgili:** Heian Nidan, Heian Yondan, kiba dachi, Heian Shodan

---

## 4. karate-tekki-shodan

### TR

**title:** Tekki Shodan nedir, nasıl çalışılır?

**meta:** Tekki Shodan, neredeyse tamamı kiba dachi'de, tek çizgi üzerinde yana ilerleyen 29 hareketli Shotokan katasıdır. Kökeni ve çalışma önerisi.

**nedir**
Tekki Shodan ("demir at, birinci seviye"), neredeyse tamamı kiba dachi'de yapılan ve tek bir çizgi üzerinde yana ilerleyen Shotokan katasıdır.[^stf][^mw4][^kan4] JKA el kitabı ve kulüp kaynakları kataya 29 hareket verir.[^jka][^stf][^mw4] Heian katalarından farklı olarak ileri ya da geri hareket yoktur, ilerleme yana doğrudur.[^mw4][^kan4] Katada "nami gaeshi" (geri dönen dalga) adı verilen bacak tekniği geçer.[^mw4][^kan4]

Kısa tarih: Katanın eski adı Naihanchi'dir. Bugünkü üç Tekki katası (Shodan, Nidan, Sandan) bu katadan gelir.[^jka][^mw4][^wkn] Kökeni kesin olarak bilinmez.[^kan4][^wkn] Naihanchi adıyla Shuri-te kökenli ekollerde de çalışılır.[^kan4][^wkn]

**adimlar** (program önerisi)
1. Önce duruşu kur, bkz. `karate-kiba-dachi`. Dizler içe çökmesin, sırt dik kalsın.[^ibkd]
2. Yana adımları tek başına, yavaş çalış.
3. Dizlerde ya da belde ağrı hissedersen alçaklığı azalt, hocana danış.

**sik_hatalar**
- Kiba dachi'de dizlerin içe çökmesi.[^ibkd]
- Ayak uçlarının dışa açılması.[^ibkd]
- Gövdeyi öne eğmek.[^ibkd]

**ilgili:** `karate-kiba-dachi`, `karate-heian-sandan`, `karate-jion`

### EN

**title:** Tekki Shodan: what it is and how to practise it

**meta:** Tekki Shodan is a 29-move Shotokan kata performed almost entirely in horse stance, moving sideways along one line. Origins and practice tips.

**nedir**
Tekki Shodan ("iron horse, first level") is performed almost entirely in kiba dachi, moving sideways along a single line.[^stf][^mw4][^kan4] The JKA manual and club sources give it 29 moves.[^jka][^stf][^mw4] Unlike the Heian kata there is no forward or backward travel, only sideways movement.[^mw4][^kan4] It includes a leg technique called nami gaeshi ("returning wave").[^mw4][^kan4]

Short history: the kata was originally called Naihanchi, and today's three Tekki kata (Shodan, Nidan, Sandan) derive from it.[^jka][^mw4][^wkn] Its origin is not known for certain.[^kan4][^wkn] Shuri-te based styles still practise it under the name Naihanchi.[^kan4][^wkn]

**adimlar** (practice suggestions)
1. Build the stance first (see kiba dachi): knees not collapsing, back upright.[^ibkd]
2. Drill the sideways steps on their own, slowly.
3. If your knees or back hurt, raise the stance and ask your instructor.

**sik_hatalar**
- Knees collapsing inward in kiba dachi.[^ibkd]
- Feet turning out.[^ibkd]
- Leaning the upper body forward.[^ibkd]

**ilgili:** kiba dachi, Heian Sandan, Jion

---

## 5. karate-jion

### TR

**title:** Jion kata nedir, nasıl çalışılır?

**meta:** Jion, Shotokan'ın 47 hareketli klasik katasıdır. Adının anlamı, kökeni, karakteri ve çalışma önerisi bu rehberde.

**nedir**
Jion, Shotokan'ın klasik katalarından biridir. JKA el kitabı ve kulüp kaynakları kataya 47 hareket verir.[^jka][^stf][^mw5] Zenkutsu dachi ve kiba dachi gibi temel duruşlara dayanır.[^wkj][^mw5] Jion, Jiin ve Jitte katalarıyla bir grup oluşturur. Üçü de aynı açılış selamıyla (sol el sağ elin üzerinde) başlar.[^wkj][^mw5][^kan5] Heian katalarıyla ortak özellikler taşır.[^mw5][^kan5]

Karakteri: JKA el kitabı katayı Buda'nın içte güç, dışta sükunet ilkesine benzetir. Martial Way de güç ile alçakgönüllülüğü birlikte ister.[^jka][^mw5] Teknikleri sade görünür, bu yüzden temel eksiklikleri hemen açığa çıkarır.[^mw5][^kan5]

İsim ve köken (kaynaklar çelişiyor): Stanford listesi adı "tapınak sesi", Martial Way ise "sevgi ve iyilik" diye çevirir.[^stf][^mw5] Adın Jion-ji adlı bir Budist tapınağıyla bağlantılı olduğu söylenir; bu adla birçok tapınak olduğu için hangisi olduğu bilinmez.[^mw5][^kan5][^wkj] Kanazawa kataların bu tapınakta geliştirilmiş olabileceğini düşünür. Bu bir tahmindir, kanıt değil.[^wkj] Yaratıcısı bilinmez.[^mw5][^kan5]

**adimlar** (program önerisi)
1. Önce Heian katalarını rahat yap; Jion onlarla ortak özellikler taşır.[^mw5][^kan5]
2. Duruşlara odaklan, bkz. `karate-zenkutsu-dachi`, `karate-kiba-dachi`.
3. Tamamını ancak parçalar oturduktan sonra yap. Ağrıda dur, hocana danış.

**sik_hatalar**
- Sade göründüğü için duruş ve güç kalitesini ihmal etmek.[^mw5][^kan5]
- Kiba dachi'de dizlerin içe çökmesi, ayak uçlarının dışa açılması.[^ibkd]

**ilgili:** `karate-jitte`, `karate-heian-sandan`, `karate-tekki-shodan`, `karate-kiba-dachi`

### EN

**title:** Jion kata: what it is and how to practise it

**meta:** Jion is a classical 47-move Shotokan kata. Meaning of the name, origins, character and practice tips.

**nedir**
Jion is one of the classical Shotokan kata; the JKA manual and club sources give it 47 moves.[^jka][^stf][^mw5] It rests on basic stances such as zenkutsu dachi and kiba dachi.[^wkj][^mw5] Jion, Jiin and Jitte form a group that opens with the same salute, left hand over the right.[^wkj][^mw5][^kan5] It shares features with the Heian kata.[^mw5][^kan5]

Character: the JKA manual compares it to the Buddhist ideal of inner strength with outward calm; Martial Way likewise asks for strength together with humility.[^jka][^mw5] Its techniques look simple, so it quickly exposes weak fundamentals.[^mw5][^kan5]

Name and origin (sources disagree): Stanford translates the name "temple sound", Martial Way "love and goodness".[^stf][^mw5] It is said to be linked to a Buddhist temple called Jion-ji, but many temples share that name and which one is unknown.[^mw5][^kan5][^wkj] Kanazawa suggests the kata may have been devised there; this is speculation, not evidence.[^wkj] Its creator is unknown.[^mw5][^kan5]

**adimlar** (practice suggestions)
1. Be comfortable with the Heian kata first; Jion shares features with them.[^mw5][^kan5]
2. Work on the stances (zenkutsu dachi, kiba dachi).
3. Link the whole kata only once the parts settle. Stop if anything hurts and ask your instructor.

**sik_hatalar**
- Neglecting stance and power quality because the kata looks simple.[^mw5][^kan5]
- Kiba dachi faults: knees collapsing inward, feet turning out.[^ibkd]

**ilgili:** Jitte, Heian Sandan, Tekki Shodan, kiba dachi

---

## Taslaktan çıkarılıp bekleyen iddialar (TODO.md §3b adayı)
- Gyaku tsuki: Abernethy'nin kalça dönüşü eleştirisi ve arka topuk (sayfa açılıyor ama içerik boş); baş yüksekliği, merkez hat, kiai (yalnız Martial Way); Okinawa ekollerinde bütün beden sıralaması (yalnız Wikipedia Tsuki).
- Shuto uchi: tate/yoko yayları shuto'ya özgü kaynak; mastoid, kaburga, köprücük hedefleri; inside/outside knifehand ile haito ilişkisi; shuto uchi/uke ayrımı (Donahue, Medium 403); ekoller arası kullanım.
- Heian Sandan: Itosu'nun tarihi (Wikipedia 1880'ler, Kanzenki ~1904); duruş listesi, osae uke, tate shuto uke, bağlı adımlar ve yavaş adım (yalnız Martial Way); Shorin-ryu / Shito-ryu / Wado-ryu karşılaştırması.
- Tekki Shodan: kosa ashi, haiwan nagashi uke + tate uraken, kagi/morote zuki, baş çevirmeleri, kalça titreşimi (yalnız Martial Way); Shorin-ryu kyu düzeyi, sağdan başlama, naihanchi dachi (yalnız Wikipedia); Itosu/Matsumura rivayeti, üçe bölünme.
- Jion: Matsumura atfı, Itosu yolu, 1930-40 nekoashi → kokutsu değişikliği, Shito-ryu farkı, açılış duruşu ve teknik listesi.

## Seed metni bulguları (kod değişmedi)
- `karate-gyaku-tsuki` "en çok puan getiren teknik": kaynak yok, kaldırılmalı.
- `karate-shuto-uchi` "içten ve dıştan iki hat": JKA'da işaret parmağı kenarı ayrı teknik (haito). Kaldırılmalı ya da "serçe parmağı kenarı" yapılmalı.
- `karate-heian-sandan` "meşhur yavaş dönüşlü fumikomi bölümü": doğrulanmadı (Bertel yavaş hareket anmıyor, Martial Way'in yavaş adımı tate shuto uke). Kaldırılmalı.

## Kaynaklar (hepsi 2026-11-21'de açıldı)

[^jka]: Japan Karate Association, Technical Division, *Technical Manual for the Instructor* (PDF, Yale Karate sitesinde barındırılıyor), https://karate.sites.yale.edu/sites/default/files/files/tech_manual_instructor.pdf. s. 27-28: gyaku zuki ön duruşta arka bacakla aynı kolla, kalça tam döner, yumruk kalçada, öndeki el kalçaya çekilir, arka bacak itilir, kalça yere paralel, üst gövde dik. Shuto: elin dış kenarı, süpürür gibi vuruş, şakak/boyun yanı/karın/kol hedefleri; açık el: parmaklar bitişik, başparmak avuca bastırılmış, bilek sıkı; haito ayrı teknik; chudan shuto uke ayrı blok. Kata tablosu: Heian Sandan 20, Tekki Shodan 29, Jion 47; Heian eski adı Pinan, Tekki eski adı Naihanchi; Jion "Buda'nın içsel güç ve dıştan sükunet ilkesi". (1)
[^ber]: André Bertel (Shotokan 8. dan), "Heian Sandan", 7 Şubat 2022, https://andrebertel.blogspot.com/2022/02/heian-sandan.html. 20 hareket, kiai 10 ve 20; morote uke, nukite, kentsui uchi, empi, uraken, fumikomi, kiba dachi. (2-3)
[^mw]: The Martial Way, "Gyaku-zuki", https://themartialway.com.au/?p=7016. Zenkutsu dachi, kalça ana güç, arka bacak katkı, yumruk avuç yukarı kalçada, temas öncesi avuç aşağı, temasta beden kilitlenir. (3)
[^wkg]: Wikipedia, "Gyaku-zuki", https://en.wikipedia.org/wiki/Gyaku-zuki. Oi zuki'nin karşılığı, zenkutsu dachi, kalça dönüşü vuruşu destekler. (4, destekleyici)
[^wkts]: Wikipedia, "Tsuki", https://en.wikipedia.org/wiki/Tsuki. Gyaku: ön bacak ve yumruk karşı yanlı. Avuç yukarı başlar, son anda aşağı döner. Shotokan kalçayı ana güç sayar. Temasta beden gerilir, arka bacak itilir. Hikite yüksekliği kalçadan koltuk altına değişir, yumruk kadar dikkat ister. (4, destekleyici)
[^gkr]: GKR Karate, "First Kata Technical Checklists", https://www.gkrkarate.com/about-gkr/orange-belt-7th-kyu/first-kata-technical-checklists/. Hikite yüzen kaburgaların hemen üstüne. (3)
[^kbj]: Karate by Jesse, "The famous 5 hip twist exercises of Luca Valdesi", https://www.karatebyjesse.com/the-famous-5-hip-twist-exercises-of-luca-valdesi/. Kalça yumrukla birlikte döner, hikite kuvvetle geri çekilir. (3-4)
[^wkk]: Wikipedia, "Knifehand strike", https://en.wikipedia.org/wiki/Knifehand_strike. Başparmağın karşı kenarı, serçe parmaktan bileğe; hedefler arasında boyun, şakak, üst kol. (4, destekleyici)
[^stk]: Stanford Karate, "Kihon: strikes", https://karate.groups.stanford.edu/resources/kihon/strikes. Shuto uchi dairesel (roundhouse) vuruşlar arasında; vuruşlar blok olarak da kullanılabilir; azami kontrolle çalışılır. (3)
[^stf]: Stanford Karate, "Kata", https://karate.groups.stanford.edu/resources/kata. Heian Sandan 20 "Peaceful Mind, Third Level"; Tekki Shodan 29 "Iron Horse, First Level"; Jion 47 "Temple Sound". (3)
[^mw3]: The Martial Way, "Heian San-dan", https://www.themartialway.com.au/heian-sandan/. Girişte 20 hareket, dökümde 21 adım; ilk kiba dachi ve fumikomi; teknikler; iki kiai; Pinan, Itosu, Funakoshi, Shodan/Nidan yer değişimi. (3)
[^kan]: Kanzenki Karate Club, "Heian Sandan", https://garenewing.co.uk/kanzenki/kata_03Hsandan.php. Itosu (~1904), yaratma/Channan'dan bölme belirsiz; kiba dachi ve fumikomi'yi tanıtır; Funakoshi adı değiştirdi ve ilk ikisini yer değiştirdi, Sandan üçüncü kaldı. (3)
[^wkp]: Wikipedia, "Pinan", https://en.wikipedia.org/wiki/Pinan. Itosu; Channan ile ilişki belirsiz; Funakoshi Heian adı; Shodan/Nidan sıra farkı. (4, destekleyici)
[^ibkd]: Kiba dachi hataları, docs/team/content/verified/2026-11-13-b37-ilk-5-sayfa.md içinde onaylı ([^mwk][^fmk]). (3, onaylı)
[^mw4]: The Martial Way, "Tekki Sho-dan", https://www.themartialway.com.au/tekki-shodan/. 29 sayım, neredeyse tamamı kiba dachi, tek çizgi, ileri-geri yok, ashi nami gaeshi; Tekki üç kata, kökü Naihanchi. (3)
[^kan4]: Kanzenki, "Tekki Shodan", https://garenewing.co.uk/kanzenki/kata_06Tshodan.php. Demir at, kiba dachi, tek çizgide yana; eski adı Naihanchi; köken kanıtlanamaz; Shuri-te ekollerinin standardı; nami gaeshi. (3)
[^wkn]: Wikipedia, "Naihanchi", https://en.wikipedia.org/wiki/Naihanchi. Tekki'nin kökü Naihanchi, üç kata; köken rivayetleri "reported/possibly" diye geçer; Shorin-ryu'da öğretilir. (4, destekleyici)
[^mw5]: The Martial Way, "Jion", https://www.themartialway.com.au/jion/. 47 sayım, "Love and Goodness", Jion-ji belirsiz, yaratıcı bilinmez, Heian ile ortak malzeme, kiba ve zenkutsu dachi, güç ve alçakgönüllülük, sade olduğu için temeli gösterir, Jiin/Jitte grubu ve ortak selam. (3)
[^wkj]: Wikipedia, "Jion kata group", https://en.wikipedia.org/wiki/Jion_kata_group. Ortak açılış (sol el sağın üzerinde), Kanazawa'nın Jion-ji tahmini, Shotokan'da ön ve binici duruş vurgusu. (4, destekleyici)
[^kan5]: Kanzenki, "Jion", https://garenewing.co.uk/kanzenki/kata_11Jion.php. Köken ve anlam belirsiz, Jion-ji bağlantısı, Heian ile ortak özellikler, sade görünen teknikler, Jitte ve Jiin ile ortak selam. (3)

Açılamayan ya da kullanılmayan kaynaklar: iainabernethy.com/node/4520 (açıldı, makale içeriği yok), medium.com Donahue (403), websites.umich.edu/~shotokan/kihon.html (403), i-budo reverse punch (404). Wikipedia "Open-hand strikes" açıldı, "unreliable source" etiketli, kullanılmadı.
