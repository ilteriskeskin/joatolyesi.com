---
type: kata
target: app/kata_content.py (B-40 şablonu; slug "karate-heian-godan")
discipline: karate
status: draft
---

# B-37 üçüncü parti: Heian Godan (2026-11-22)

`CONTENT["karate-heian-godan"][lang] = {title, meta, nedir, adimlar, sik_hatalar, ilgili}`. Yazım makronsuz Hepburn. `adimlar` program önerisidir. Tüm ilgili slug'lar `app/seed.py`'de var olduğu `grep` ile doğrulandı (heian-yondan, heian-sandan, zenkutsu-dachi, tekki-shodan, kiba-dachi, jion).

Yazım sırasında bilerek dışarıda bırakılanlar: kiai hareket numaraları (kaynaklar çelişiyor), Itosu tarihi (Wikipedia 1880'ler, Kanzenki/Martial Way ~1904), Kusanku atfı (yalnız Kanzenki), teknik dökümü ve gerçek-kullanım (bunkai) yorumları (tek kaynak), "ilk yüksek sıçrama" ifadesi kesin dille (Bertel'in sözü, atıfla yazıldı).

## TR

**title:** Heian Godan nedir, nasıl çalışılır?

**meta:** Heian Godan, Shotokan'ın 23 hareketli beşinci ve son Heian katasıdır. Sıçrama (tobi), kosa dachi'ye iniş, kiai ve çalışma önerisi bu rehberde.

**nedir**
Heian Godan, Shotokan'daki beş Heian katasının beşincisi ve serinin sonuncusudur. Adı "barışçıl zihin, beşinci seviye" diye çevrilir.[^stf][^kan][^ber] JKA el kitabı ve kulüp kaynakları kataya 23 hareket verir.[^jka][^stf][^ber][^mw] Heian serisinin finali olarak, Tekki Shodan'dan önce gelir.[^kan][^wkp]

Katanın en bilinen özelliği sıçramasıdır (tobi). Martial Way kataya seride sıçrama içeren ilk kata der. André Bertel de sıçramayı katada "Shotokan katalarındaki ilk yüksek sıçrama" olarak anar. Kanzenki ve Martial Way sıçramanın alçak bir kosa dachi'ye inişle bittiğini yazar.[^ber][^mw][^kan] JKA el kitabı kosa dachi için genel bir kural verir: sıçramadan ya da atlayarak ilerlemeden sonra bir bacakla öne inilir, hemen ardından arka ayak öndekinin arkasına konur. Ağırlık iniş anında iki ayağa yayılırsa denge kaybedilebilir.[^jka]

Katada ayrıca iki kiai vardır. Kaynaklar yerini farklı hareketlere koyar (sayım biçimi farklı olduğu için), bu yüzden kiai noktalarını hocanın öğrettiği sıraya göre öğren.[^ber][^mw] Öne çıkan tekniklerden bazıları morote uke, juji uke, nagashi uke ve mikazuki geri'dir.[^ber][^mw] Bertel'in dökümü, katanın başında mizu nagare no kamae adlı duruşu da sayar.[^ber]

Kısa tarih: Heian katalarının eski adı Pinan'dır. JKA el kitabı Heian serisini "sonraki 15 kataya köprü" diye tarif eder.[^jka] Pinan katalarını Yasutsune Itosu düzenlemiştir. Bunları sıfırdan mı yarattığı, yoksa Channan gibi daha eski bir katadan mı türettiği belli değildir.[^kan][^wkp] Funakoshi adı "Heian" olarak değiştirdi ve ilk iki katanın sırasını değiştirdi. Godan iki adlandırmada da beşincidir.[^kan][^wkp]

Bu sayfa Shotokan sürümünü anlatır. Başka ekolden geliyorsan ya da sıra farklıysa hocanın tarifini izle.[^wkp]

**adimlar** (program önerisi)
1. Heian Yondan'ı oturtmadan başlama. Godan seride ondan sonra gelir, bkz. `karate-heian-yondan`.[^kan][^stf]
2. Sıçramayı bütün kataya ekleme. Önce yalnız inişi çalış: kosa dachi'de arka ayağı öndekinin arkasına koy, ağırlığı iki ayağa yaymadan.[^jka]
3. Duruş geçişleri için `karate-zenkutsu-dachi` sayfasına bak. Ağrı olursa dur, hocana danış.

**sik_hatalar**
- Kosa dachi'ye inerken ağırlığı iki ayağa yaymak, dengeyi kaybetmek.[^jka]
- Kiai yerini kaynaklardaki farklı sayımlardan alıp hocanın öğrettiğiyle karıştırmak.[^ber][^mw]

**ilgili:** `karate-heian-yondan`, `karate-heian-sandan`, `karate-tekki-shodan`, `karate-zenkutsu-dachi`

## EN

**title:** Heian Godan: what it is and how to practise it

**meta:** Heian Godan is the fifth and final Shotokan Heian kata, 23 moves. The jump (tobi), landing in kosa dachi, kiai and practice tips.

**nedir**
Heian Godan is the fifth and last of the five Shotokan Heian kata; the name is translated "peaceful mind, fifth level".[^stf][^kan][^ber] The JKA manual and club sources give it 23 moves.[^jka][^stf][^ber][^mw] As the series finale it comes before Tekki Shodan.[^kan][^wkp]

Its best-known feature is the jump (tobi). Martial Way calls it the first kata of the series with a jump, and André Bertel describes it as the first high jump in the Shotokan kata. Kanzenki and Martial Way say the jump ends with a landing in a low kosa dachi.[^ber][^mw][^kan] The JKA manual gives a general rule for kosa dachi: after a jump or leaping step you land with one leg forward and place the rear foot behind the front one; landing with weight on both feet can cost you your balance.[^jka]

There are two kiai. Sources place them on different moves (the move numbering differs), so learn the kiai points the way your instructor teaches them.[^ber][^mw] Techniques include morote uke, juji uke, nagashi uke and mikazuki geri.[^ber][^mw] Bertel's breakdown also lists the stance mizu nagare no kamae near the start.[^ber]

Short history: the Heian kata were originally called Pinan, and the JKA manual describes the series as a bridge to the next 15 kata.[^jka] They were arranged by Yasutsune Itosu; whether he created them or derived them from an older kata such as Channan is unclear.[^kan][^wkp] Funakoshi renamed them Heian and swapped the first two. Godan is fifth under both names.[^kan][^wkp]

This page describes the Shotokan version. If you train in another style or your order differs, follow your instructor.[^wkp]

**adimlar** (practice suggestions)
1. Learn Heian Yondan first; Godan comes after it (see Heian Yondan).[^kan][^stf]
2. Do not add the jump to the whole kata at first. Drill the landing alone: rear foot behind the front foot in kosa dachi, weight not spread over both feet.[^jka]
3. See zenkutsu dachi for stance transitions. Stop if anything hurts and ask your instructor.

**sik_hatalar**
- Landing in kosa dachi with weight on both feet and losing balance.[^jka]
- Taking kiai positions from sources that count differently and mixing them with what your instructor teaches.[^ber][^mw]

**ilgili:** Heian Yondan, Heian Sandan, Tekki Shodan, zenkutsu dachi

---

## Seed metni kontrolü (kod değişmedi)
Seed (`app/seed.py` 563-566): "23 hareket: mizu nagare kamae, sıçrama (tobi) ve zemin geçişi. Heian serisinin finali."
- "23 hareket": doğrulandı (JKA, Stanford, Bertel, Martial Way).
- "sıçrama (tobi)": doğrulandı (Bertel, Martial Way, Kanzenki).
- "Heian serisinin finali": doğrulandı (5. kata; Kanzenki).
- "mizu nagare kamae": yalnız Bertel'de (hareket 3 ve 6). Martial Way ve Kanzenki duruş adını anmıyor. Taslakta Bertel'e atfla "listeler" biçiminde yumuşatıldı. Fact-checker karar versin.
- "zemin geçişi": KAYNAKSIZ. Hiçbir kaynakta yok. Taslağa alınmadı, seed'den çıkarılmalı. `[DOĞRULANAMADI: zemin geçişi]`
- "Seride en yüksek sıçrama / ilk" gibi ifade: yalnız Bertel/Martial Way; kesin dille yazılmadı.

## Çıkarılıp bekleyen iddialar (TODO.md §3b adayı)
- Kiai hareket numaraları: Bertel 12 ve 19 (23'lük sayım, kiai tobi-komi'de), Martial Way 11 ve 18 (oi zuki sonrası ve ikinci morote uke sonrası). Çelişiyor, yazılmadı.
- Itosu tarihi: Wikipedia 1880'ler / 1895'te okullara girdi, Kanzenki ve Martial Way ~1904. Çelişiyor, yazılmadı.
- Anko Itosu'nun Kusanku'dan da uyarladığı (yalnız Kanzenki).
- Mizu nagare no kamae'nin ikinci kaynakla teyidi ve gerçek-kullanım (ude-gatame, seoi nage) yorumları (yalnız Bertel).
- Kata dökümü (kagi-tsuki, manji-uke, renoji-dachi gibi teknikler) kaynaklar arasında farklı; yazılmadı.
- Bazı Shito-ryu dojolarında Godan'ın sıra olarak dördüncü olması (Wikipedia); yalnız kısa uyarı olarak hocaya yönlendirme yapıldı.

## Kaynaklar (hepsi 2026-11-22'de açıldı)

[^jka]: Japan Karate Association, Technical Division, *Technical Manual for the Instructor* (PDF), https://karate.sites.yale.edu/sites/default/files/files/tech_manual_instructor.pdf. Kata tablosu: Heian Godan 23 hareket; Heian eski adı Pinan; Heian katalarını (Karate-do Kyohan) "sonraki 15 kataya köprü" olarak tarif eder. Duruşlar bölümü: kosa dachi sıçrama/atlama sonrası, bir bacakla öne iniş, arka ayak öndekinin arkasına, ağırlık iki ayakta olursa denge kaybı. (1)
[^ber]: André Bertel (Shotokan 8. dan), "Heian Godan", https://andrebertel.blogspot.com/2022/02/heian-godan.html. 23 hareket; iki kiai (12 ve 19); mizu nagare no gamae hareket 3 ve 6; 17-19 arası "Shotokan katalarında ilk yüksek sıçrama" (tobi-komi); teknikler: morote uke, juji uke, nagashi uke, mikazuki geri, mae enpi. (2)
[^mw]: The Martial Way, "Heian Godan", https://www.themartialway.com.au/heian-godan/. 23 hareket; iki kiai (11 ve 18 sayımıyla); seride ilk sıçrama (tobi-komi), alçak kosa dachi'ye iniş; teknikler: morote uke, juji uke, nagashi uke, mikazuki geri, shuto uchikomi, manji uke. (3)
[^kan]: Kanzenki Karate Club, "Heian Godan", https://garenewing.co.uk/kanzenki/kata_05Hgodan.php. "Peaceful form, fifth level"; kosa dachi'ye sıçrama; Itosu, Channan'dan yaratma ya da bölme belirsiz; Funakoshi adı Heian yaptı, ilk ikiyi yer değiştirdi; Godan Yondan'dan sonra, Tekki Shodan'dan önce. (3)
[^stf]: Stanford Karate, "Kata", https://karate.groups.stanford.edu/resources/kata. Heian Godan 23 hareket, "Peaceful Mind, Fifth Level". (3)
[^wkp]: Wikipedia, "Pinan", https://en.wikipedia.org/wiki/Pinan. Pinan Godan standart sırada beşinci; bazı Shito-ryu dojolarında dördüncü; Itosu; Channan ilişkisi belirsiz. (4, destekleyici)

Not: Bertel, Martial Way ve Kanzenki sayfaları WebFetch özetleriyle okundu; Bertel'in kiai/sayım ayrıntıları ve Martial Way'in 11/18 sayımı fact-checker tarafından sayfa açılarak tekrar teyit edilmeli. Wikipedia "Pinan" sayfasında sıçrama/kosa dachi/hareket sayısı geçmiyor.
