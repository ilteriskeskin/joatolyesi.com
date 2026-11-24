---
type: kata
target: app/kata_content.py (B-40 şablonu; slug "karate-heian-godan")
discipline: karate
status: verified
source_draft: docs/team/content/drafts/2026-11-22-b37-heian-godan.md
---

# B-37 üçüncü parti: Heian Godan, onaylı metin (2026-11-22)

Bu dosyada yalnız onaylı metin var. Koda aynen girer: `CONTENT["karate-heian-godan"][lang] = {title, meta, nedir, adimlar, sik_hatalar, ilgili}`. `adimlar` alanı program önerisidir; içindeki olgusal parçalar kaynaklıdır. Yazım makronsuz Hepburn.

## Karar tablosu

| Slug | Karar | Özet |
|---|---|---|
| karate-heian-godan | ONAY (düzeltilmiş) | 23 hareket, eski adı Pinan, "sonraki 15 kataya köprü", Tekki Shodan'dan önce gelmesi ve kosa dachi iniş kuralı JKA eğitmen el kitabı (PDF metni çıkarılarak) ile doğrulandı. Bertel, Martial Way ve Kanzenki sayfaları açıldı. Ad çevirisi Bertel'de yok, atıf Martial Way'e kaydırıldı. "Seride ilk sıçrama" yanlış aktarılmış: Martial Way "ilk Shotokan katası" der, düzeltildi. "Alçak" kosa dachi yalnız Martial Way'de, çıkarıldı. Kiai farkı yalnız sayım farkı değil (Bertel ikinciyi juji uke inişine, Martial Way sonraki morote uke'ye koyuyor), gerekçe parantezi çıkarıldı. Mizu nagare kamae Martial Way'de de geçiyor (katanın başında): iki kaynak, kaldı. Kaynaklarda hata olarak geçmeyen kiai maddesi `sik_hatalar`dan çıkarıldı. Funakoshi cümlesine önceki partide onaylı Martial Way Sandan sayfası eklendi. |

---

## karate-heian-godan

### TR

**title:** Heian Godan nedir, nasıl çalışılır?

**meta:** Heian Godan, Shotokan'ın 23 hareketli beşinci ve son Heian katasıdır. Sıçrama (tobi), kosa dachi'ye iniş, kiai ve çalışma önerisi bu rehberde.

**nedir**
Heian Godan, Shotokan'daki beş Heian katasının beşincisi ve serinin sonuncusudur. Adı "barışçıl zihin, beşinci seviye" diye çevrilir.[^stf][^mw] JKA el kitabı ve kulüp kaynakları kataya 23 hareket verir.[^jka][^stf][^ber][^mw] Heian serisinin finali olarak, Tekki Shodan'dan önce gelir.[^jka][^stf][^kan]

Katanın en bilinen özelliği sıçramasıdır (tobi). Martial Way onu sıçrama içeren ilk Shotokan katası olarak anar; André Bertel de sıçramayı Shotokan katalarındaki ilk yüksek sıçrama diye tarif eder. Bertel, Martial Way ve Kanzenki sıçramanın kosa dachi'de bittiğini yazar.[^ber][^mw][^kan] JKA el kitabı kosa dachi için genel bir kural verir: sıçramadan ya da atlayarak ilerlemeden sonra bir bacakla öne inilir, hemen ardından arka ayak öndekinin arkasına konur. Ağırlık iniş anında iki ayağa yayılırsa denge kaybedilebilir.[^jka]

Katada iki kiai vardır. Kaynaklar bunları farklı hareketlere koyar, bu yüzden kiai noktalarını hocanın öğrettiği sıraya göre öğren.[^ber][^mw] Öne çıkan tekniklerden bazıları morote uke, juji uke, nagashi uke ve mikazuki geri'dir.[^ber][^mw] Bertel ve Martial Way, katanın başındaki mizu nagare no kamae duruşunu da anar.[^ber][^mw]

Kısa tarih: Heian katalarının eski adı Pinan'dır. JKA el kitabı Heian serisini "sonraki 15 kataya köprü" diye tarif eder.[^jka] Pinan katalarını Yasutsune Itosu düzenlemiştir. Bunları sıfırdan mı yarattığı, yoksa Channan gibi daha eski bir katadan mı türettiği belli değildir.[^kan][^mw][^wkp] Funakoshi adı "Heian" olarak değiştirdi ve ilk iki katanın sırasını değiştirdi. Godan iki adlandırmada da beşincidir.[^kan][^mw3][^wkp]

Bu sayfa Shotokan sürümünü anlatır. Başka ekolden geliyorsan ya da sıra farklıysa hocanın tarifini izle.[^wkp]

**adimlar** (program önerisi)
1. Heian Yondan'ı oturtmadan başlama. Godan seride ondan sonra gelir, bkz. `karate-heian-yondan`.[^kan][^stf]
2. Sıçramayı bütün kataya ekleme. Önce yalnız inişi çalış: kosa dachi'de arka ayağı öndekinin arkasına koy, ağırlığı iki ayağa yaymadan.[^jka]
3. Duruş geçişleri için `karate-zenkutsu-dachi` sayfasına bak. Ağrı olursa dur, hocana danış.

**sik_hatalar**
- Kosa dachi'ye inerken ağırlığı iki ayağa yaymak, dengeyi kaybetmek.[^jka]

**ilgili:** `karate-heian-yondan`, `karate-heian-sandan`, `karate-tekki-shodan`, `karate-zenkutsu-dachi`

### EN

**title:** Heian Godan: what it is and how to practise it

**meta:** Heian Godan is the fifth and final Shotokan Heian kata, 23 moves. The jump (tobi), landing in kosa dachi, kiai and practice tips.

**nedir**
Heian Godan is the fifth and last of the five Shotokan Heian kata; the name is translated "peaceful mind, fifth level".[^stf][^mw] The JKA manual and club sources give it 23 moves.[^jka][^stf][^ber][^mw] As the series finale it comes before Tekki Shodan.[^jka][^stf][^kan]

Its best-known feature is the jump (tobi). Martial Way calls it the first Shotokan kata with a jump, and André Bertel describes it as the first high jump in the Shotokan kata. Bertel, Martial Way and Kanzenki say the jump ends in kosa dachi.[^ber][^mw][^kan] The JKA manual gives a general rule for kosa dachi: after a jump or leaping step you land with one leg forward and place the rear foot behind the front one; landing with weight on both feet can cost you your balance.[^jka]

There are two kiai. Sources place them on different moves, so learn the kiai points the way your instructor teaches them.[^ber][^mw] Techniques include morote uke, juji uke, nagashi uke and mikazuki geri.[^ber][^mw] Bertel and Martial Way also mention the mizu nagare no kamae posture at the start of the kata.[^ber][^mw]

Short history: the Heian kata were originally called Pinan, and the JKA manual describes the series as a bridge to the next 15 kata.[^jka] They were arranged by Yasutsune Itosu; whether he created them or derived them from an older kata such as Channan is unclear.[^kan][^mw][^wkp] Funakoshi renamed them Heian and swapped the first two. Godan is fifth under both names.[^kan][^mw3][^wkp]

This page describes the Shotokan version. If you train in another style or your order differs, follow your instructor.[^wkp]

**adimlar** (practice suggestions)
1. Learn Heian Yondan first; Godan comes after it (see Heian Yondan).[^kan][^stf]
2. Do not add the jump to the whole kata at first. Drill the landing alone: rear foot behind the front foot in kosa dachi, weight not spread over both feet.[^jka]
3. See zenkutsu dachi for stance transitions. Stop if anything hurts and ask your instructor.

**sik_hatalar**
- Landing in kosa dachi with weight on both feet and losing balance.[^jka]

**ilgili:** Heian Yondan, Heian Sandan, Tekki Shodan, zenkutsu dachi

---

## Taslaktan çıkarılıp bekleyen iddialar (TODO.md §3b adayı)
- Kiai hareketleri: Bertel 12 (oi zuki) ve 19 (sıçrama sonrası gedan juji uke); Martial Way 11 (oi zuki) ve 18 (sıçrama sonrası morote uke). İkinci kiai'nin tekniği farklı, yalnız sayım farkı değil.
- "Alçak" kosa dachi (yalnız Martial Way).
- Itosu tarihi (Wikipedia 1880'ler, Kanzenki/Martial Way ~1904); Kusanku'dan uyarlama (yalnız Martial Way).
- Mizu nagare kamae'nin hareket numaraları (3 ve 6) ve ude-gatame/fırlatma yorumları (yalnız Bertel / Kanzenki).
- Martial Way'in adım dökümü 22'ye kadar numaralı (metin 23 der); tam döküm yazılmadı.

## Seed metni kararı (kod değişmedi)
- "23 hareket", "sıçrama (tobi)", "Heian serisinin finali": doğrulandı.
- "mizu nagare kamae": Bertel + Martial Way (iki orta kaynak), kalır.
- "zemin geçişi": hiçbir kaynakta yok, silinmeli.
- Yalnız silmeyle son hâl, TR: "23 hareket: mizu nagare kamae, sıçrama (tobi). Heian serisinin finali." EN değişmez: "23 moves with the jump — the series finale."

## Kaynaklar (hepsi 2026-11-22'de açıldı)

[^jka]: Japan Karate Association, Technical Division, *Technical Manual for the Instructor* (PDF), https://karate.sites.yale.edu/sites/default/files/files/tech_manual_instructor.pdf. Metin çıkarılarak okundu. Kata tablosu: Heian Godan 23, ardından Tekki Shodan; Heian eski adı Pinan; Heian katası "sonraki 15 kataya köprü". Duruşlar bölümü (f): kosa dachi'de sıçrama/atlayarak adım sonrası bir bacakla öne iniş, arka ayak öndekinin arkasına; inişte ağırlık iki ayaktaysa denge kaybı olabilir. (1)
[^ber]: André Bertel, "Heian Godan", https://andrebertel.blogspot.com/2022/02/heian-godan.html. 23 hareket; iki kiai (12, 19); hareket 3 ve 6'da mizu nagare no gamae; 17-19 "Shotokan katalarında ilk yüksek sıçrama", 19'da kosa dachi; morote uke, juji uke, nagashi uke, mikazuki geri. Ad çevirisi vermez. (2-3)
[^mw]: The Martial Way, "Heian Godan", https://www.themartialway.com.au/heian-godan/. "Peaceful Mind - fifth level"; 23 hareket (döküm 22'ye kadar numaralı); sıçrama içeren ilk Shotokan katası; sıçrayıp alçak kosa dachi'ye iniş; iki kiai; katanın başındaki mizu nagare kamae; morote uke, juji uke, nagashi uke, mikazuki geri; Pinan'ı Itosu uyarladı. (3)
[^mw3]: The Martial Way, "Heian San-dan", https://www.themartialway.com.au/heian-sandan/. Funakoshi Heian adı, Shodan/Nidan yer değişimi. 2026-11-21 partisinde açıldı ve onaylandı. (3)
[^kan]: Kanzenki Karate Club, "Heian Godan", https://garenewing.co.uk/kanzenki/kata_05Hgodan.php. Kosa dachi'ye sıçrama; Itosu'nun sıfırdan mı yarattığı yoksa Channan'ı mı böldüğü belirsiz; Funakoshi Pinan'ı Heian yaptı, ilk ikisini yer değiştirdi; sayfa sırası Yondan → Godan → Tekki Shodan. Ad çevirisi "peaceful form" (biraz farklı), kullanılmadı. (3)
[^stf]: Stanford Karate, "Kata", https://karate.groups.stanford.edu/resources/kata. Heian Godan 23, "Peaceful Mind, Fifth Level"; sıra Yondan → Godan → Tekki Shodan. (3)
[^wkp]: Wikipedia, "Pinan", https://en.wikipedia.org/wiki/Pinan. Itosu; Channan ilişkisi belirsiz; Funakoshi Heian adı; Shodan/Nidan farkı ekol farkı olarak geçer, Funakoshi'ye atfedilmez (bu atıf Kanzenki + Martial Way Sandan'a dayanır); ekole göre sıra farkı ("citation needed" etiketli). (4, destekleyici)
