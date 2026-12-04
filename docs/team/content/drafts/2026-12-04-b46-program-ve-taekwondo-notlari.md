---
type: guide
target: app/i18n/strings.py program_finished (B-46a); app/guide_content.py PROGRAMS["taekwondo"] (B-46b)
discipline: tüm branşlar (a); taekwondo (b)
status: draft
---

# B-46 — program sonu metni + taekwondo rehber notları (2026-12-04)

Not: `guide_content.py` satırları 2026-12-04 itibarıyla; `:744` (Taegeuk 1) B-44'te onaylı, burada yok. Kaynaklara erişim 2026-12-04.

## A. Program sayfası (strings.py)

**A1. `program_finished`** — EN `strings.py:310`, TR `:846`. Tüm programlarda ortak (`program_detail.html:39`); buton zaten branşa göre (`:40`).
- Eski EN: "You finished the program. Well done. Next up: the katas."
- Eski TR: "Programı tamamladın. Tebrikler. Sırada katalar."
- Sorun: taekwondoda "kata" değil poomsae; bokken/jo programında kata günü yok, sonraki adım rehberdeki kata sayfası.
- Yeni TR: "Programı tamamladın. Tebrikler. Sırada kata ya da poomsae; temeller oturunca aşağıdan devam et."
- Yeni EN: "You finished the program. Well done. Next up: kata or poomsae, once the basics feel solid. Continue below."
- Kaynak: yeni olgu yok; B-45 onaylı ifadeyle ("kata ya da poomsae", "temeller oturunca") ve B-33 ilkesiyle aynı.
- Dev: anahtar aynı kalır, yalnız iki dizgi değişir.

**A2. `program_for_whom` (:312/:848) ve `program_next_kata_link` (:311/:847):** değişiklik gerekmiyor. Yalnız jo fallback'i; şablon (`program_detail.html:9`, `:40`) diğer branşlarda `_bokken/_karate/_taekwondo` anahtarlarını kullanıyor.

## B. `app/guide_content.py` taekwondo bölümü

**B1. İntro, :727-731 (TR) ve :736-738 (EN)**
- Eski TR: "…Tekme sanatı olduğu için solo programın yarısı bacak hazırlığıdır: 10 dk dinamik esneme + denge, 15 dk tekme tekrarları (her tekmeden 10'ar, iki bacak), 10 dk poomsae. Poomsae'yi aynada çalış; duruş yüksekliğin sabit kalmalı."
- Eski EN: "Taekwondo's forms are poomsae; the WT colour-belt set is Taegeuk 1-8. Half of solo practice is leg preparation."
- Sorun: "yarısı bacak hazırlığı" ve dakika dağılımı kaynaksız; onaylı programla çelişiyor (programda önce duruş/blok/yumruk, ap chagi 3. hafta, poomsae son hafta, günde yaklaşık 10-20 dk). EN, TR'nin yarısı kadar.
- Yeni TR: "Taekwondoda kata karşılığı poomsae'dir; Kukkiwon (WT) sisteminde renk kuşağı poomsae'leri Taegeuk 1-8'dir. Solo çalışmada önce duruşlar, bloklar, yumruk ve öne tekme, sonra poomsae gelir; 30 günlük program bu sırayı izler (günde yaklaşık 10-20 dakika, tekrar sayıları tavsiyedir). Poomsae'yi aynada çalış; duruş yüksekliğin sabit kalsın. Duruşları ve tekmeleri zorlama; rahatsızlık hissedersen dur ve hocana danış."
- Yeni EN: "Taekwondo's forms are poomsae; the Kukkiwon (WT) colour-belt set is Taegeuk 1-8. In solo practice the basics come first (stances, blocks, the punch, the front kick), then poomsae; the 30-day program follows that order (about 10-20 minutes a day, rep counts are suggestions). Practise poomsae in front of a mirror and keep your stance height steady. Don't force stances or kicks; if something feels wrong, stop and ask your teacher."
- Kaynak: onaylı program `verified/2026-11-30-30-gun-taekwondo-programi.md` (açıklama, sıralama ilkesi, güvenlik cümlesi); Taegeuk 1-8 renk kuşağı seti: [1][2].
- Dev: iki intro dizgisini değiştir.

**B2. :746 Taegeuk 2**
- Eski TR: "olgul (yüz) seviye teknikleri ve daha çok ap chagi eklenir." EN: "Adds face-level techniques and more front kicks."
- Sorun: yüz bloğu (eolgul makki) Taegeuk 1'de zaten var (onaylı program); Taegeuk 2'de listelenen tek tekme ap chagi, "daha çok" kaynaksız. Yazım "olgul" → "eolgul".
- Yeni TR: "Taegeuk 1'in tekniklerine yüz hizasına yumruk (eolgul bandae jireugi) ve ap seogi'den ap gubi'ye geçiş eklenir; tekme ve yumruk bağlanır."
- Yeni EN: "Builds on Taegeuk 1 with a high (face-level) punch, transitions from walking to front stance, and kick-and-punch combinations."
- Kaynak: [3] (7. geup; ap chagi tek tekme; eolgul bandae jireugi; ap gubi); [4] ("high punch", walking→long front stance, kick-punch combo yeni).

**B3. :750 Taegeuk 4** (ek bulgu)
- Eski TR: "yop chagi (yan tekme) ve dwit kubi (geri duruş) ağırlığı; zorluk sıçraması burada." EN: "Side kicks and back stance — the difficulty jump."
- Sorun: dwit gubi Taegeuk 3'te de var; "zorluk sıçraması" kaynaksız/öznel; "kubi" → "gubi" (WT).
- Yeni TR: "yop chagi (yan tekme) ilk kez burada gelir; dwit gubi (geri duruş) ve ap gubi ile birlikte çalışılır."
- Yeni EN: "The side kick (yop chagi) appears for the first time here, alongside back and front stance."
- Kaynak: [5] (Taegeuk 4: ap chagi + yeop chagi); [3b] (Taegeuk 3'te yalnız ap chagi); [6] (dwit gubi).

**B4. :752 Taegeuk 5** (ek bulgu)
- Eski TR: "me jumeok (çekiç yumruk), palkup (dirsek) ve sıçramalı geçişler." EN: "Hammer fist, elbows and jumping transitions."
- Sorun: kaynaktaki teknik listesinde sıçrama/kayma yok.
- Yeni TR: "me jumeok (çekiç yumruk), deung jumeok (sırt yumruk) ve palkup (dirsek) vuruşları; yan duruşlar."
- Yeni EN: "Hammer fist, back fist and elbow strikes; side stances."
- Kaynak: [7].

**B5. :758 Taegeuk 8** (ek bulgu)
- Eski TR: "sıçramalı çift ap chagi (dubal dangsong). Siyah kuşak sınavının katası." EN: "The black-belt exam form with the jumping double front kick."
- Sorun: NBTKDA "çift ap chagi"yi sıçrama değil, havada iki ayakla vurulan teknik olarak ayrı listeliyor (sıçramalı ön tekme ayrı madde); Taegeuk 8 kaynaklarda 1. geup, "siyah kuşak sınavı" desteği yok; Wikipedia dan serisini Koryo'dan başlatıyor.
- Yeni TR: "renk kuşağı serisinin son poomsae'si; çift ap chagi (dubal dangsong) ve sıçramalı ap chagi içerir."
- Yeni EN: "The last poomsae of the colour-belt series; includes the double front kick and a jumping front kick."
- Kaynak: [8] (Taegeuk 8: 1. geup, double front kick ve jumping front kick ayrı), [9] (Taegeuk 8 renk kuşağı serisinin sonu).
- Not: Taegeuk 8'in dan sınavında kullanımı doğrulanamadı; yazılmaz.

**B6. :760 Koryo ve ötesi** (ek bulgu)
- Eski TR: "...Her dan derecesinin kendi formu vardır." (:759 level "1. dan+")
- Sorun: dan-poomsae eşlemesi açılan kaynaklarda doğrulanamadı; dokuz formluk dan serisi [9] ✅.
- Yeni TR: "Siyah kuşak (dan) serisi dokuz poomsae'dir: Koryo, Keumgang, Taebaek ve devamı." Yeni EN: "The black-belt (dan) series has nine poomsae: Koryo, Keumgang, Taebaek and on."
- `level` "1. dan+": dan eşlemesi doğrulanamadığı için "Siyah kuşak" / "Black belt" önerilir.

**B7. :766 Ap chagi**
- Eski TR: "Öne tekme: diz göğse, ayak topuyla it. Tüm tekmelerin anasıdır — günde 20+20." EN: "Front kick — the mother of all kicks."
- Sorun: "günde 20+20" kaynaksız (programda 10 tekrar tavsiyesi var); "diz göğse" kaynakta bel hizası; "tüm tekmelerin anası" öznel.
- Yeni TR: "Öne tekme: diz yukarı çekilir, parmaklar geride, ayak topuyla vurulur; bacak kontrolle geri çekilir. Taegeuk 1'in tekmesidir; yavaş ve alçak hedefle başla."
- Yeni EN: "Front kick: knee up, toes pulled back, strike with the ball of the foot, then retract with control. The kick of Taegeuk 1; start slow and low."
- Kaynak: [10], [11] (onaylı program denetim [8]).

**B8. :767 Dollyo chagi** (ek bulgu)
- Eski TR: "...destek ayağı 90-180° döner, kalça devrilir, ayak sırtıyla vur. Taekwondonun imzası." EN: "Roundhouse — taekwondo's signature."
- Sorun: açı aralığı ve "kalça devrilir" kaynaksız; "imza" öznel. Taegeuk 6'da ilk görülür [12].
- Yeni TR: "Dairesel tekme: diz kalkar, kalça döner, destek ayağında dönülür; ayak sırtı ya da topuyla yatay vurulur. Taegeuk 6'da gelir."
- Yeni EN: "Roundhouse kick: knee up, hips turn, pivot on the support foot, strike horizontally with the instep or ball of the foot. Appears in Taegeuk 6."
- Kaynak: [10], [12].

**B9. :768-771 diğer tekmeler** (ek, kısa)
- :768 yop chagi: "gövde hedefin tersine yatar" kaynaksız → "gövde yaklaşık 90° döner, ayak kılıcıyla itiş" [10]. EN uyumlu.
- :769 dwit chagi: "Dönüşü kısa tut" kaynaksız → çıkar; "topukla, düz hat üzerinde, omuz üstünden bakış" [10].
- :770 "Naeryo" → "Naeryeo chagi" (WT/Wikipedia yazımı); "esnemeden yapma" kalabilir (ısınma uyarısı serbest).
- :771 "Ap hurigi / Bandal": "yarım ay tekmeleri" ve "modern müsabakanın hızlı skorları" kaynaksız; "ap hurigi" adı doğrulanamadı. Öneri: satırı çıkar ya da yalnız "Hurigi (kanca tekme): diz dollyo gibi kalkar, ayak yay çizerek topukla vurur" [10] (adı "huryeo chagi" olarak da geçer; hocaya sor notu).

**B10. :777 Momtong jireugi**
- Eski TR: "Gövdeye düz yumruk; karşı el kalçaya çekilir. Poomsae'nin en sık tekniği." EN: "Middle punch — the most frequent poomsae technique."
- Sorun: "karşı el kalçaya" TKD kaynağında doğrulanamadı (program denetim [7], aynı gerekçe); "en sık" kaynaksız.
- Yeni TR: "Gövde hizasına düz yumruk; Taegeuk 1'in temel vuruşudur. Karşı elin nereye çekileceğini hocanın gösterdiği gibi yap." Yeni EN: "Straight punch to the midsection; the basic strike of Taegeuk 1. Follow your teacher's line for the other hand."
- Kaynak: [13] (Taegeuk 1 bandae/baro jireugi).

**B11. :778 Sonnal chigi** (ek)
- "içe ve dışa" kalır (Taegeuk 3'te sonnal an chigi [14]); "Sonnal mok chigi boyun hedeflidir": terim açılan kaynaklarda yok; genel bilgi "boynun yanı sık hedef" [10]. Öneri: "mok chigi" adını çıkar, "boyun gibi üst hedeflere" yaz.

**B12. :779 Palkup chigi**
- Eski TR: "Dirsek darbesi; Taegeuk 5'te tanışırsın." EN: "Elbow strike (from Taegeuk 5)."
- Doğrulandı: Taegeuk 5'te dirsek vuruşları var, 1-4'te listelenmiyor [7][3][5]. Değişiklik gerekmiyor; isteğe bağlı yumuşatma: "Taegeuk 5'te karşına çıkar".

**B13. :785 Arae makki**
- Eski TR: "Aşağı blok: kol karşı omuzdan diz üstüne süpürür." EN: "Low block."
- Sorun: "karşı omuzdan" kaynaksız; kaynak: kol vücudun önünden aşağı süpürülür, dizin hemen üstünde biter.
- Yeni TR: "Aşağı blok: kol vücudun önünden aşağı süpürülür, dizin hemen üstünde biter." EN: "Low block: the arm sweeps down across the body and stops just above the knee."
- Kaynak: [10]; program (bölüm 4 madde 3).

**B14. :786 Momtong makki**
- Eski TR: "Gövde bloğu: içe (an) ve dışa (bakat) iki yönü de çalış." EN: "Middle block, inward and outward."
- Sorun: ad programla uyumsuz; "bakat" → WT "bakkat".
- Yeni TR: "Momtong an makki / bakkat makki" adı ile: "Gövde bloğu: içe (an) Taegeuk 1'den, dışa (bakkat) Taegeuk 6'dan tanışırsın; ikisini de çalış." EN: "Middle block: inward (an) from Taegeuk 1, outward (bakkat) in Taegeuk 6."
- Kaynak: [13], [15] (Taegeuk 6 momtong bakkat makgi). `name` alanı: "Momtong makki (an / bakkat)".

**B15. :787 Olgul makki**
- Eski TR: "Yüz bloğu: ön kol alnın üstünde 45°." EN: "High block."
- Sorun: ad "eolgul makki" (program); "45°" kaynaksız.
- Yeni TR: "Yukarı blok: kol yüzün önünden yükselir, başın üstünde ve önünde biter." EN: "High block: the arm rises past the face and finishes above and in front of the head."
- Kaynak: [10]; program (madde 5; ollyeo makgi eş adı). `name`: "Eolgul makki".

**B16. :788 Sonnal makki** (ek)
- Eski TR: "El kılıcıyla çift blok, dwit kubi ile birlikte." EN: "Double knife-hand block in back stance."
- Sorun: "çift" kaynaksız (kaynak: ön kol yayla süpürür, arka el kalçaya); "kubi" → "gubi".
- Yeni TR: "El kılıcıyla blok: ön kol içten dışa yay çizer, arka el kalçaya çekilir. Taegeuk 3'te dwit gubi ile gelir." EN: "Knife-hand block: the front arm sweeps in an arc, the rear hand pulls to the hip. Appears in Taegeuk 3, in back stance."
- Kaynak: [10], [14].

**B17. :794 Ap seogi**
- Eski TR: "Yürüyüş duruşu: doğal adım genişliği. Taegeuk 1-3'ün ana duruşu." EN: "Walking stance."
- Sorun: "Taegeuk 1-3'ün ana duruşu" kaynaksız; program denetim [4]'te yalnız "Taegeuk 1'in çoğu hareketi" doğrulandı.
- Yeni TR: "Yürüyüş duruşu: normal bir yürüme adımı kadar açık, bacaklar düz; yüksek bir duruş. Taegeuk 1'in hareketlerinin çoğu bu duruşta yapılır." EN: "Walking stance: a normal walking step, both legs straight; a high stance. Most Taegeuk 1 moves are done in it."
- Kaynak: [16] (Wikipedia stances: "walking step, both legs straightened"); [17] (NBTKDA: ap seogi yüksek); [13].

**B18. :795 Ap kubi**
- Eski TR: "Uzun ön duruş: karatedeki zenkutsu'nun karşılığı." EN: "Long front stance."
- Sorun: "kubi" → "gubi"; zenkutsu eşlemesi hiçbir açılan kaynakta yok.
- Yeni TR: "Ap gubi: ön diz bükük, arka bacak düz; ap seogi'den uzun ve alçak bir duruş." EN: "Ap gubi (front stance): front knee bent, back leg straight; longer and lower than ap seogi." `name`: "Ap gubi". Karate karşılaştırması çıkarılır (ağırlık dağılımı da yazılmaz, bkz. program denetim [5]).
- Kaynak: [16], [17].

**B19. :796 Dwit kubi**
- Eski TR: "Geri duruş: ağırlık %70 arkada, ayaklar L." EN: "Back stance, 70% rear."
- Sorun: %70 kaynaksız (kaynak "ağırlığın çoğu arka bacakta" diyor; ITF'te 50-50 anlatılıyor, kaynaklar çelişiyor); "ayaklar L" doğrulanamadı.
- Yeni TR: "Dwit gubi: geri duruş; ağırlığın büyük kısmı arka bacakta. Ağırlık dağılımı okuldan okula değişebilir; hocanın gösterdiği gibi yap." EN: "Dwit gubi (back stance): most of the weight on the back leg. Exact distribution varies between schools; follow your teacher." `name`: "Dwit gubi".
- Kaynak: [16].

**B20. :797 Juchum seogi**
- Eski TR: "Binici duruş: Taegeuk 7 ve Keumgang'ın temeli." EN: "Horse stance."
- Sorun: Keumgang bağı kaynaksız; Taegeuk 7'de var [18].
- Yeni TR: "Binici duruş: ayaklar geniş ve öne bakar, dizler bükük. Taegeuk 7'de geçer." EN: "Riding (horse) stance: wide, forward-facing feet, bent knees. Appears in Taegeuk 7."
- Kaynak: [16], [18].

## Kaynaklar (erişim 2026-12-04)

- [1] Wikipedia, Poomsae, https://en.wikipedia.org/wiki/Poomsae: Taegeuk 1-8 renk kuşağı, Taegeuk 8 serinin sonu; dan serisi dokuz form, Koryo'dan başlar.
- [2] NBTKDA, https://www.nbtkda.com/taegeuk-1 (onaylı program kaynağı).
- [3] NBTKDA Taegeuk 2, https://www.nbtkda.com/taegeuk-2; [3b] Taegeuk 3, https://www.nbtkda.com/taegeuk-3 (yalnız ap chagi, sonnal makgi, dwit gubi).
- [4] Wikipedia, Taegeuk Ee Jang, https://en.wikipedia.org/wiki/Taegeuk_Ee_Jang (high punch, geçiş, tekme-yumruk kombinasyonu yeni).
- [5] NBTKDA Taegeuk 4, https://www.nbtkda.com/taegeuk-4 (ap chagi, yeop chagi).
- [6] NBTKDA Taegeuk 3 (dwit gubi), bkz. [3b].
- [7] NBTKDA Taegeuk 5, https://www.nbtkda.com/taegeuk-5 (çekiç/sırt yumruk, palgup, yan duruşlar; sıçrama yok).
- [8] NBTKDA Taegeuk 8, https://www.nbtkda.com/taegeuk-8 (1. geup; double front kick ve jumping front kick ayrı).
- [9] Bkz. [1].
- [10] Wikipedia, List of taekwondo techniques, https://en.wikipedia.org/wiki/List_of_taekwondo_techniques (ap chagi, dollyeo, yeop, dwit, naeryeo, hurigi, sonnal, palgup, arae/eolgul/sonnal makgi tarifleri).
- [11] taekwondopreschool.com/frontkick_ball.html (ayak topu; onaylı programdan).
- [12] NBTKDA Taegeuk 6, https://www.nbtkda.com/taegeuk-6 (dollyeo chagi, batangson an makgi).
- [13] NBTKDA Taegeuk 1 tablosu, https://www.nbtkda.com/s/Taegeuk-1-NBTKDA-Poomsae-Chart.pdf (onaylı programdan).
- [14] Bkz. [3b] (sonnal an chigi, sonnal makgi).
- [15] Bkz. [12] (momtong bakkat makgi).
- [16] Wikipedia, Taekwondo stances, https://en.wikipedia.org/wiki/Taekwondo_stances (ap seogi, ap/dwit gubi "çoğu ağırlık arka bacakta", juchum).
- [17] NBTKDA, https://www.nbtkda.com/pstances (ap seogi yüksek, ap gubi alçak; onaylı programdan).
- [18] NBTKDA Taegeuk 7, https://www.nbtkda.com/taegeuk-7 (riding stance, gawi makgi, mureup chigi).

## Açık / emin olunmayanlar
- Kukkiwon ve WT'nin kendi teknik sayfaları açılmadı; kaynaklar NBTKDA (orta, Kukkiwon müfredatını izleyen kulüp) ve Wikipedia (destekleyici). Fact-checker mümkünse Kukkiwon terminolojisiyle karşılaştırsın.
- Dan-poomsae eşlemesi ve Taegeuk 8'in dan sınavında kullanımı doğrulanamadı: yazılmadı.
- Yazım (yop/yeop, dollyo/dollyeo, palkup/palgup) dosya içinde tutarlı kalsın; yalnız program onayıyla çelişenler (eolgul, gubi) değiştirildi.
