"""Kata/teknik detay sayfaları için slug'a göre içerik (B-40 şablonu, B-37 ilk parti).

İÇERİK KURALI: Metinler yalnız docs/team/content/verified/ altındaki fact-checker onaylı
dosyalardan aynen alınır (kaynak: 2026-11-13-b37-ilk-5-sayfa.md). Burada olmayan slug
sayfası eski görünümde kalır. Onaylı dosyada EN için yalnız title/meta/özet vardır;
bu yüzden EN'de adımlar ve hatalar boştur (şablon boş bölümü göstermez).

Yapı: CONTENT[slug][lang] = {title, meta, nedir, adimlar, sik_hatalar, ilgili}.
`ilgili` slug listesidir; DB'de olmayanlar sayfada atlanır.
"""

CONTENT: dict[str, dict[str, dict]] = {
    "tkd-dwit-chagi": {
        "tr": {
            "title": "Dwit chagi (geri tekme) nedir, nasıl yapılır?",
            "meta": "Dwit chagi, taekwondoda topukla yapılan geri tekmedir. Adımlarını, sık yapılan hataları ve ilgili tekmeleri bu rehberde bul.",
            "nedir": (
                'Dwit chagi ("dwi chagi" diye de yazılır) taekwondonun geri tekmesidir. Vücut hedeften dönülür, '
                "ardından arka bacak düz bir hatta hedefe sürülür. Vuruş yüzeyi topuktur. Dönüş dairesel bir spin "
                "değildir: önce gövde döner, sonra tekme düz bir çizgide gider."
            ),
            "adimlar": [
                "Dövüş duruşundan, ayaklarının ön kısmı üzerinde dönerek sırtını hedefe çevir.",
                "Dönüş boyunca rakibi gözden kaçırma. Taekwondo kaynaklarının çoğu omuz üstünden bakmayı öğretir. Bazı eğitmenler ise koltuk altından ya da düz bakmayı önerir. Okulunun tarifini hocana sor.",
                "Tekme atacak bacağın ayağını destek bacağının dizine yakın çek.",
                "Bacağı düz bir hatta geri sür. Ayak bileği bükülü, parmaklar hafif aşağı baksın; yalnız topuk temas etsin.",
                "Bacağı aynı hattan geri topla, sonra ayağı yere bırak ve dengede kal.",
            ],
            "sik_hatalar": [
                "Bacağı düz hat yerine daire çizerek savurmak.",
                "Topuk yerine ayak tabanının ön kısmıyla vurmak.",
                "Başı geç döndürüp rakibi bir an görememek.",
                "Bacağı geri toplamadan yere bırakmak ya da dönüşte savrulup dengeyi kaybetmek.",
            ],
            "ilgili": ["tkd-ap-chagi", "tkd-yop-chagi", "tkd-dollyo-chagi"],
        },
        "en": {
            "title": "Dwit chagi (back kick): what it is and how to do it",
            "meta": "Dwit chagi is taekwondo's back kick, delivered with the heel. Learn the steps, common mistakes and related kicks.",
            "nedir": (
                "Dwit chagi (also spelled dwi chagi) turns the body away from the target and drives the rear leg "
                "straight back, striking with the heel. It is a turn followed by a linear kick, not a circular spin. "
                "Chamber the foot near the supporting knee, kick in a straight line with the ankle flexed, then pull "
                "the leg back along the same line before setting it down. Most taekwondo sources teach looking over "
                "the shoulder; some coaches prefer other cues, so follow your instructor. Common errors: circling the "
                "leg, hitting with the ball of the foot, turning the head late, dropping the leg without re-chambering. "
                "Related: front kick, side kick, roundhouse."
            ),
            "adimlar": [],
            "sik_hatalar": [],
            "ilgili": ["tkd-ap-chagi", "tkd-yop-chagi", "tkd-dollyo-chagi"],
        },
    },
    "karate-zenkutsu-dachi": {
        "tr": {
            "title": "Zenkutsu dachi nedir, nasıl yapılır?",
            "meta": "Zenkutsu dachi, karatenin ileri duruşudur. Ayak mesafesi, ön diz, arka bacak ve ağırlık dağılımını adım adım ve sık hatalarla öğren.",
            "nedir": (
                "Zenkutsu dachi karatenin ileri duruşudur. Duruş uzun ve görece dardır, ön diz bükülür ve ağırlığın "
                "çoğu ön bacağa verilir. Ağırlık oranı ve arka bacağın konumu kaynağa ve ekole göre değişir (aşağıya bak)."
            ),
            "adimlar": [
                "Ayakları uzun ve dar bir duruşta yerleştir. Yaygın tarif yana yaklaşık bir, ileri yaklaşık iki omuz genişliğidir. Uygun uzunluk, yapılan tekniğe göre değişir.",
                "Ön dizi bük, ön ayak ileri baksın.",
                "Arka bacağı uzat. Birçok tarifte arka bacak düz ya da neredeyse düzdür. Bazı ekoller arka dizi hafif bükük tutar. Arka ayak hafifçe dışa döner, açı kaynağa göre değişir. Okulunun tarifini hocana sor.",
                "Ağırlığın çoğunu ön bacağa ver. Kaynaklar farklı oranlar verir: 60/40, yaklaşık üçte iki ya da yaklaşık %80.",
            ],
            "sik_hatalar": [
                "Duruşu gereğinden kısa ya da uzun kurmak. Kısa duruşta denge kolay bozulur. Fazla uzun duruş hareketi yavaşlatır ve beli zorlayabilir.",
                "Arka ayağı aşırı dışa açmak ya da yanlış yöne çevirmek.",
            ],
            "ilgili": ["karate-kokutsu-dachi", "karate-kiba-dachi", "karate-choku-tsuki", "karate-oi-tsuki"],
        },
        "en": {
            "title": "Zenkutsu dachi: what it is and how to do it",
            "meta": "Zenkutsu dachi is karate's front stance. Learn foot spacing, front knee, rear leg and weight distribution, plus common mistakes.",
            "nedir": (
                "Zenkutsu dachi is a long, fairly narrow stance with a bent front knee and most of the weight on the "
                "front leg. A common guideline is about one shoulder-width across and two front to back, adjusted to "
                "the technique. The rear leg is straight or nearly straight in most descriptions, though some schools "
                "keep a slight bend. The rear foot turns out slightly, at an angle that varies by source. Weight ratios "
                "also vary (60/40, about two-thirds, about 80%), so follow your instructor. Common errors: a stance too "
                "short or too long, and a rear foot turned out too far. Related: kokutsu dachi, kiba dachi, choku tsuki, oi tsuki."
            ),
            "adimlar": [],
            "sik_hatalar": [],
            "ilgili": ["karate-kokutsu-dachi", "karate-kiba-dachi", "karate-choku-tsuki", "karate-oi-tsuki"],
        },
    },
    "tkd-naeryo-chagi": {
        "tr": {
            "title": "Naeryo chagi (baltalama tekmesi) nedir, nasıl yapılır?",
            "meta": "Naeryo chagi, taekwondoda topuğun yukarıdan aşağı indiği baltalama tekmesidir. Adımları ve sık yapılan hataları bu rehberde bul.",
            "nedir": (
                'Naeryo chagi ("naeryeo chagi" diye de yazılır) taekwondonun baltalama tekmesidir (axe kick). Bacak '
                "yukarı kaldırılır, sonra topuk ya da ayak tabanı hedefe yukarıdan aşağı indirilir."
            ),
            "adimlar": [
                "Dengeli bir duruştan başla. Destek dizi hafif bükük olsun, destek ayağı biraz dışa dönsün.",
                "Bacağı hedefin üzerine kaldır. Kaynaklar farklı yollar anlatır: bacağı düz kaldırmak, içten ya da dıştan yay çizerek kaldırmak ya da önce dizi göğüs hizasına çekmek.",
                "Tepe noktasından topuğu (ya da ayak tabanını) hedefe doğru aşağı indir.",
                "Tekmeden sonra ayağı kontrollü biçimde yere bırak ve dengeni koru.",
            ],
            "sik_hatalar": [
                "Bacağı kontrol edebileceğinden yükseğe kaldırmak. Denge geriye kaçar, düşme riski doğar.",
                "Tekmeden sonra dengeyi kaybetmek.",
            ],
            "ilgili": ["tkd-ap-chagi", "tkd-dollyo-chagi", "tkd-yop-chagi", "tkd-dwit-chagi"],
        },
        "en": {
            "title": "Naeryo chagi (axe kick): what it is and how to do it",
            "meta": "Naeryo chagi is taekwondo's axe kick: the leg rises and the heel drops down. Learn the steps and common mistakes.",
            "nedir": (
                "Naeryo chagi (also spelled naeryeo chagi) raises the leg above the target and brings the heel or sole "
                "down onto it. Start balanced with the standing knee slightly bent and the standing foot turned a little "
                "outward. Lift the leg straight, in an arc, or from a chest-level chamber depending on your school, drop "
                "the heel, then set the foot down under control. Common errors: lifting higher than you can control, "
                "losing balance after the kick. Related: front kick, roundhouse, side kick, back kick."
            ),
            "adimlar": [],
            "sik_hatalar": [],
            "ilgili": ["tkd-ap-chagi", "tkd-dollyo-chagi", "tkd-yop-chagi", "tkd-dwit-chagi"],
        },
    },
    "karate-kiba-dachi": {
        "tr": {
            "title": "Kiba dachi nedir, nasıl yapılır?",
            "meta": "Kiba dachi, karatenin binici duruşudur. Ayak genişliği, diz ve sırt yerleşimi ile sık yapılan hataları adım adım öğren.",
            "nedir": (
                'Kiba dachi ("binici duruşu") karatede ayakların paralel ve geniş açıldığı, dizlerin büküldüğü ve '
                "ağırlığın iki ayağa eşit dağıldığı temel duruştur. Sırt dik tutulur. Ayak genişliği ve duruş yüksekliği "
                "okula göre değişir. Ayakların paralel olması ortak özelliktir."
            ),
            "adimlar": [
                "Ayakları paralel ve ileri bakacak şekilde, omuz genişliğinden geniş aç. Tarifler bir ile iki omuz genişliği arasında değişir.",
                "Dizleri bükerek alçal ve ağırlığı iki ayağa eşit ver.",
                "Sırtı dik tut.",
                "Dizleri hafifçe dışa doğru tut ve içe çökmelerine izin verme. Bazı tariflerde diz ve ayaklar hafif içe bakar. Okulunun tarifini hocana sor.",
            ],
            "sik_hatalar": [
                "Dizlerin içe çökmesi.",
                "Ayakların paralelliğini bozup ayak uçlarını dışa açmak.",
                "Gövdeyi öne eğmek ya da kalçayı geriye çıkarmak. Sırt dik kalmalı.",
            ],
            "ilgili": ["karate-zenkutsu-dachi", "karate-kokutsu-dachi", "karate-choku-tsuki"],
        },
        "en": {
            "title": "Kiba dachi (horse stance): what it is and how to do it",
            "meta": "Kiba dachi is karate's horse stance: wide, parallel feet, low centre. Learn set-up, knee position and common mistakes.",
            "nedir": (
                "Kiba dachi uses wide, parallel feet (one to two shoulder-widths, depending on the source), bent knees, "
                "weight shared evenly and an upright back. Width and height vary by school. Most descriptions keep the "
                "knees pressed slightly outward, though some teach a slight inward angle, so follow your instructor. "
                "Common errors: knees collapsing inward, feet turning out, leaning forward or sticking the hips back. "
                "Related: zenkutsu dachi, kokutsu dachi, choku tsuki."
            ),
            "adimlar": [],
            "sik_hatalar": [],
            "ilgili": ["karate-zenkutsu-dachi", "karate-kokutsu-dachi", "karate-choku-tsuki"],
        },
    },
    # B-37 ikinci parti (2026-11-21): docs/team/content/verified/2026-11-21-b37-ikinci-parti.md
    "karate-gyaku-tsuki": {
        "tr": {
            "title": "Gyaku tsuki (ters yumruk) nedir, nasıl yapılır?",
            "meta": "Gyaku tsuki, karatede ön bacağın karşı yanındaki elle atılan ters yumruktur. Kalça dönüşü, hikite ve sık yapılan hataları adım adım öğren.",
            "nedir": "Gyaku tsuki (\"gyaku zuki\" diye de yazılır) karatenin ters yumruğudur. Zenkutsu dachi'de, öndeki bacağın karşı yanındaki elle, yani arka bacakla aynı yandaki elle atılan düz yumruktur. Ön bacakla aynı yandaki elle atılan oi tsuki'den bu yönüyle ayrılır. Shotokan'da gücün ana kaynağı kalça dönüşüdür. Temas anında arka bacak da yere itilerek vuruşa katılır.\n\nHikite elinin nerede biteceği okula göre değişir. JKA el kitabı kalçanın yanını tarif eder, bazı dojolar yüzen kaburgaların hemen üstünü öğretir. Ekoller arasında kalçadan koltuk altına kadar değişebilir. Okulunun tarifini hocana sor.",
            "adimlar": [
                "Zenkutsu dachi'de dur. Duruşun ayrıntısı için zenkutsu dachi.",
                "Yumruk atacak el kalçada, avuç içi yukarı bakarak beklesin.",
                "Öndeki eli geri çekerken (hikite) kalçayı hızla çevir ve yumruğu düz bir hatta ileri sür.",
                "Kalçayı döndürürken yere paralel tut. Üst gövde bükülmesin, dik kalsın.",
                "Yumruk hedefe varmadan hemen önce avuç aşağı dönsün.",
                "Temas anında arka bacağı yere it ve bedeni bir an ger.",
            ],
            "sik_hatalar": [
                "Kalçayı döndürürken eğmek ya da üst gövdeyi bükmek.",
                "Yumruğu avuç aşağı döndürmeden temas etmek.",
                "Hikite eline az dikkat etmek. Geri çeken el de yumruk kadar çalışılmalı.",
                "Temasta bedeni germemek, arka bacağı itmemek.",
            ],
            "ilgili": [
                "karate-oi-tsuki",
                "karate-choku-tsuki",
                "karate-zenkutsu-dachi",
            ],
        },
        "en": {
            "title": "Gyaku tsuki (reverse punch): what it is and how to do it",
            "meta": "Gyaku tsuki is karate's reverse punch, thrown with the hand opposite the front leg. Learn hip rotation, hikite and common mistakes.",
            "nedir": "Gyaku tsuki (also spelled gyaku zuki) is karate's reverse punch: a straight punch from zenkutsu dachi thrown with the hand opposite the front leg, i.e. on the same side as the rear leg. Oi tsuki, by contrast, uses the same-side hand. In Shotokan the hips are the main power source, and the rear leg pushes into the floor at contact.\n\nWhere the pulling hand (hikite) finishes depends on the school: the JKA manual places it at the side of the hip, some dojos teach just above the floating ribs, and styles range from hip to armpit height. Follow your instructor.",
            "adimlar": [
                "Stand in zenkutsu dachi (see zenkutsu dachi).",
                "Keep the punching fist at the hip, palm up.",
                "Pull the lead hand back (hikite) as you turn the hips quickly and drive the punch out in a straight line.",
                "Keep the hips level as they turn; the upper body stays upright, not twisted.",
                "Turn the fist palm-down just before it reaches the target.",
                "At contact, push the rear leg into the floor and tense the body for an instant.",
            ],
            "sik_hatalar": [
                "Tilting the hips or twisting the upper body during the rotation.",
                "Landing the punch without turning the fist palm-down.",
                "Neglecting the pulling hand; it deserves as much attention as the punch.",
                "No tension and no rear-leg push at contact.",
            ],
            "ilgili": [
                "karate-oi-tsuki",
                "karate-choku-tsuki",
                "karate-zenkutsu-dachi",
            ],
        },
    },
    "karate-shuto-uchi": {
        "tr": {
            "title": "Shuto uchi (el kılıcı vuruşu) nedir, nasıl yapılır?",
            "meta": "Shuto uchi, karatede elin serçe parmağı kenarıyla atılan el kılıcı vuruşudur. El şekli, vuruş yüzeyi, hedefler ve sık hataları öğren.",
            "nedir": "Shuto uchi (\"el kılıcı vuruşu\", İngilizcede knifehand strike) karatede elin dış kenarıyla, yani serçe parmağı tarafındaki kenarla yapılan vuruştur. JKA el kitabı onu süpürür gibi giden bir vuruş olarak tarif eder. Stanford karate kaynağı da shuto uchi'yi dairesel (mawashi) vuruşlar arasında sayar. Aynı el şekli blokta da kullanılır (shuto uke).",
            "adimlar": [
                "El şeklini kur: dört parmak birbirine sıkıca bitişik, başparmak bükülüp avucun iç tarafına bastırılmış, bilek sıkı.",
                "Elin serçe parmağı tarafındaki kenarıyla, süpürür gibi bir hareketle vur.",
                "Hedefi bil. Kaynaklarda boynun yanı, şakak ve kollar ortak hedefler olarak geçer.",
                "Partnerle çalışırken hedefi işaretle, tam güçle vurma. Kontrolü hiç bırakma.",
            ],
            "sik_hatalar": [
                "El kenarı yerine parmak uçlarıyla ya da avuçla temas etmek.",
                "Parmakları aralık, başparmağı gevşek bırakıp el şeklini bozmak.",
                "Partnerle çalışırken kontrolü bırakmak.",
            ],
            "ilgili": [
                "karate-shuto-uke",
                "karate-kokutsu-dachi",
                "karate-uraken-uchi",
                "karate-nukite",
            ],
        },
        "en": {
            "title": "Shuto uchi (knifehand strike): what it is and how to do it",
            "meta": "Shuto uchi is karate's knifehand strike, delivered with the little-finger edge of the hand. Learn hand shape, striking surface, targets and mistakes.",
            "nedir": "Shuto uchi is the karate knifehand strike, delivered with the outer, little-finger edge of the hand. The JKA manual describes it as a sweeping strike, and Stanford's karate resource lists it among the circular (mawashi) strikes. The same hand shape is also used to block (shuto uke).",
            "adimlar": [
                "Form the hand: four fingers pressed tightly together, thumb bent and pressed against the palm, wrist firm.",
                "Strike with the little-finger edge in a sweeping motion.",
                "Know the targets: sources agree on the side of the neck, the temple and the arms.",
                "With a partner, mark the target and never strike at full force. Keep control at all times.",
            ],
            "sik_hatalar": [
                "Making contact with the fingertips or the palm instead of the hand edge.",
                "Spread fingers or a loose thumb that break the hand shape.",
                "Losing control with a training partner.",
            ],
            "ilgili": [
                "karate-shuto-uke",
                "karate-kokutsu-dachi",
                "karate-uraken-uchi",
                "karate-nukite",
            ],
        },
    },
    "karate-heian-sandan": {
        "tr": {
            "title": "Heian Sandan nedir, nasıl çalışılır?",
            "meta": "Heian Sandan, Shotokan'ın 20 hareketli üçüncü Heian katasıdır. İlk kiba dachi ve fumikomi, kiai noktaları, kısa tarih ve çalışma önerisi.",
            "nedir": "Heian Sandan, Shotokan'daki beş Heian katasının üçüncüsüdür. Adı \"barışçıl zihin, üçüncü seviye\" diye çevrilir. JKA el kitabı ve kulüp kaynakları kataya 20 hareket verir. Martial Way'in adım dökümü 21'e kadar numaralıdır, yani sayım şekline göre rakam bir oynayabilir. Seride kiba dachi'nin ve fumikomi'nin (basarak adım) ilk görüldüğü kata olarak anılır.\n\nÖne çıkan teknikler: morote uke, nukite, tettsui (kentsui) uchi, empi, uraken ve fumikomi. Katada iki kiai vardır; André Bertel'in 20'lik sayımında 10. ve 20. hareketlerdedir.\n\nKısa tarih: Heian katalarının eski adı Pinan'dır. Pinan katalarını Yasutsune Itosu düzenlemiştir. Bunları sıfırdan mı yarattığı, yoksa Channan gibi daha eski bir katadan mı türettiği belli değildir. Funakoshi adı \"Heian\" olarak değiştirdi ve ilk iki katanın sırasını değiştirdi: Pinan Nidan Shotokan'da Heian Shodan oldu, Pinan Shodan ise Heian Nidan. Sandan iki adlandırmada da üçüncüdür.\n\nBu sayfa Shotokan sürümünü anlatır. Başka ekolden geliyorsan hocanın tarifini izle.",
            "adimlar": [
                "Heian Shodan ve Nidan'ı oturtmadan başlama. Sandan seride onlardan sonra gelir.",
                "Bu hafta yalnız kiba dachi'ye geçişleri çalış, bkz. kiba dachi.",
            ],
            "sik_hatalar": [
                "Kiba dachi'de dizlerin içe çökmesi.",
                "Kiba dachi'de ayak uçlarının dışa açılması.",
            ],
            "ilgili": [
                "karate-heian-nidan",
                "karate-heian-yondan",
                "karate-kiba-dachi",
                "karate-heian-shodan",
            ],
        },
        "en": {
            "title": "Heian Sandan: what it is and how to practise it",
            "meta": "Heian Sandan is the third Shotokan Heian kata, 20 moves. First horse stance and stamping step, kiai points, short history and practice tips.",
            "nedir": "Heian Sandan is the third of the five Shotokan Heian kata; the name is translated \"peaceful mind, third level\". The JKA manual and club sources give it 20 moves; the Martial Way breakdown numbers 21 steps, so the count can differ by one. It is described as the first kata in the series with kiba dachi and fumikomi (stamping step).\n\nKey techniques: morote uke, nukite, tettsui (kentsui) uchi, empi, uraken and fumikomi. There are two kiai; in André Bertel's 20-move count they fall on moves 10 and 20.\n\nShort history: the Heian kata were originally called Pinan and were arranged by Yasutsune Itosu; whether he created them or derived them from an older kata such as Channan is unclear. Funakoshi renamed them Heian and swapped the first two: Pinan Nidan became Heian Shodan and Pinan Shodan became Heian Nidan. Sandan is third under both names.\n\nThis page describes the Shotokan version. If you train in another style, follow your instructor.",
            "adimlar": [
                "Learn Heian Shodan and Nidan first; Sandan comes after them in the series.",
                "This week, drill only the transitions into kiba dachi (see kiba dachi).",
            ],
            "sik_hatalar": [
                "Knees collapsing inward in kiba dachi.",
                "Feet turning out in kiba dachi.",
            ],
            "ilgili": [
                "karate-heian-nidan",
                "karate-heian-yondan",
                "karate-kiba-dachi",
                "karate-heian-shodan",
            ],
        },
    },
    "karate-heian-godan": {
        "tr": {
            "title": "Heian Godan nedir, nasıl çalışılır?",
            "meta": "Heian Godan, Shotokan'ın 23 hareketli beşinci ve son Heian katasıdır. Sıçrama (tobi), kosa dachi'ye iniş, kiai ve çalışma önerisi bu rehberde.",
            "nedir": "Heian Godan, Shotokan'daki beş Heian katasının beşincisi ve serinin sonuncusudur. Adı \"barışçıl zihin, beşinci seviye\" diye çevrilir. JKA el kitabı ve kulüp kaynakları kataya 23 hareket verir. Heian serisinin finali olarak, Tekki Shodan'dan önce gelir.\n\nKatanın en bilinen özelliği sıçramasıdır (tobi). Martial Way onu sıçrama içeren ilk Shotokan katası olarak anar; André Bertel de sıçramayı Shotokan katalarındaki ilk yüksek sıçrama diye tarif eder. Bertel, Martial Way ve Kanzenki sıçramanın kosa dachi'de bittiğini yazar. JKA el kitabı kosa dachi için genel bir kural verir: sıçramadan ya da atlayarak ilerlemeden sonra bir bacakla öne inilir, hemen ardından arka ayak öndekinin arkasına konur. Ağırlık iniş anında iki ayağa yayılırsa denge kaybedilebilir.\n\nKatada iki kiai vardır. Kaynaklar bunları farklı hareketlere koyar, bu yüzden kiai noktalarını hocanın öğrettiği sıraya göre öğren. Öne çıkan tekniklerden bazıları morote uke, juji uke, nagashi uke ve mikazuki geri'dir. Bertel ve Martial Way, katanın başındaki mizu nagare no kamae duruşunu da anar.\n\nKısa tarih: Heian katalarının eski adı Pinan'dır. JKA el kitabı Heian serisini \"sonraki 15 kataya köprü\" diye tarif eder. Pinan katalarını Yasutsune Itosu düzenlemiştir. Bunları sıfırdan mı yarattığı, yoksa Channan gibi daha eski bir katadan mı türettiği belli değildir. Funakoshi adı \"Heian\" olarak değiştirdi ve ilk iki katanın sırasını değiştirdi. Godan iki adlandırmada da beşincidir.\n\nBu sayfa Shotokan sürümünü anlatır. Başka ekolden geliyorsan ya da sıra farklıysa hocanın tarifini izle.",
            "adimlar": [
                "Heian Yondan'ı oturtmadan başlama. Godan seride ondan sonra gelir, bkz. Heian Yondan.",
                "Sıçramayı bütün kataya ekleme. Önce yalnız inişi çalış: kosa dachi'de arka ayağı öndekinin arkasına koy, ağırlığı iki ayağa yaymadan.",
                "Duruş geçişleri için zenkutsu dachi sayfasına bak. Ağrı olursa dur, hocana danış.",
            ],
            "sik_hatalar": [
                "Kosa dachi'ye inerken ağırlığı iki ayağa yaymak, dengeyi kaybetmek.",
            ],
            "ilgili": [
                "karate-heian-yondan",
                "karate-heian-sandan",
                "karate-tekki-shodan",
                "karate-zenkutsu-dachi",
            ],
        },
        "en": {
            "title": "Heian Godan: what it is and how to practise it",
            "meta": "Heian Godan is the fifth and final Shotokan Heian kata, 23 moves. The jump (tobi), landing in kosa dachi, kiai and practice tips.",
            "nedir": "Heian Godan is the fifth and last of the five Shotokan Heian kata; the name is translated \"peaceful mind, fifth level\". The JKA manual and club sources give it 23 moves. As the series finale it comes before Tekki Shodan.\n\nIts best-known feature is the jump (tobi). Martial Way calls it the first Shotokan kata with a jump, and André Bertel describes it as the first high jump in the Shotokan kata. Bertel, Martial Way and Kanzenki say the jump ends in kosa dachi. The JKA manual gives a general rule for kosa dachi: after a jump or leaping step you land with one leg forward and place the rear foot behind the front one; landing with weight on both feet can cost you your balance.\n\nThere are two kiai. Sources place them on different moves, so learn the kiai points the way your instructor teaches them. Techniques include morote uke, juji uke, nagashi uke and mikazuki geri. Bertel and Martial Way also mention the mizu nagare no kamae posture at the start of the kata.\n\nShort history: the Heian kata were originally called Pinan, and the JKA manual describes the series as a bridge to the next 15 kata. They were arranged by Yasutsune Itosu; whether he created them or derived them from an older kata such as Channan is unclear. Funakoshi renamed them Heian and swapped the first two. Godan is fifth under both names.\n\nThis page describes the Shotokan version. If you train in another style or your order differs, follow your instructor.",
            "adimlar": [
                "Learn Heian Yondan first; Godan comes after it (see Heian Yondan).",
                "Do not add the jump to the whole kata at first. Drill the landing alone: rear foot behind the front foot in kosa dachi, weight not spread over both feet.",
                "See zenkutsu dachi for stance transitions. Stop if anything hurts and ask your instructor.",
            ],
            "sik_hatalar": [
                "Landing in kosa dachi with weight on both feet and losing balance.",
            ],
            "ilgili": [
                "karate-heian-yondan",
                "karate-heian-sandan",
                "karate-tekki-shodan",
                "karate-zenkutsu-dachi",
            ],
        },
    },
    "karate-tekki-shodan": {
        "tr": {
            "title": "Tekki Shodan nedir, nasıl çalışılır?",
            "meta": "Tekki Shodan, neredeyse tamamı kiba dachi'de, tek çizgi üzerinde yana ilerleyen 29 hareketli Shotokan katasıdır. Kökeni ve çalışma önerisi.",
            "nedir": "Tekki Shodan (\"demir at, birinci seviye\"), neredeyse tamamı kiba dachi'de yapılan ve tek bir çizgi üzerinde yana ilerleyen Shotokan katasıdır. JKA el kitabı ve kulüp kaynakları kataya 29 hareket verir. Heian katalarından farklı olarak ileri ya da geri hareket yoktur, ilerleme yana doğrudur. Katada \"nami gaeshi\" (geri dönen dalga) adı verilen bacak tekniği geçer.\n\nKısa tarih: Katanın eski adı Naihanchi'dir. Bugünkü üç Tekki katası (Shodan, Nidan, Sandan) bu katadan gelir. Kökeni kesin olarak bilinmez. Naihanchi adıyla Shuri-te kökenli ekollerde de çalışılır.",
            "adimlar": [
                "Önce duruşu kur, bkz. kiba dachi. Dizler içe çökmesin, sırt dik kalsın.",
                "Yana adımları tek başına, yavaş çalış.",
                "Dizlerde ya da belde ağrı hissedersen alçaklığı azalt, hocana danış.",
            ],
            "sik_hatalar": [
                "Kiba dachi'de dizlerin içe çökmesi.",
                "Ayak uçlarının dışa açılması.",
                "Gövdeyi öne eğmek.",
            ],
            "ilgili": [
                "karate-kiba-dachi",
                "karate-heian-sandan",
                "karate-jion",
            ],
        },
        "en": {
            "title": "Tekki Shodan: what it is and how to practise it",
            "meta": "Tekki Shodan is a 29-move Shotokan kata performed almost entirely in horse stance, moving sideways along one line. Origins and practice tips.",
            "nedir": "Tekki Shodan (\"iron horse, first level\") is performed almost entirely in kiba dachi, moving sideways along a single line. The JKA manual and club sources give it 29 moves. Unlike the Heian kata there is no forward or backward travel, only sideways movement. It includes a leg technique called nami gaeshi (\"returning wave\").\n\nShort history: the kata was originally called Naihanchi, and today's three Tekki kata (Shodan, Nidan, Sandan) derive from it. Its origin is not known for certain. Shuri-te based styles still practise it under the name Naihanchi.",
            "adimlar": [
                "Build the stance first (see kiba dachi): knees not collapsing, back upright.",
                "Drill the sideways steps on their own, slowly.",
                "If your knees or back hurt, raise the stance and ask your instructor.",
            ],
            "sik_hatalar": [
                "Knees collapsing inward in kiba dachi.",
                "Feet turning out.",
                "Leaning the upper body forward.",
            ],
            "ilgili": [
                "karate-kiba-dachi",
                "karate-heian-sandan",
                "karate-jion",
            ],
        },
    },
    "karate-jion": {
        "tr": {
            "title": "Jion kata nedir, nasıl çalışılır?",
            "meta": "Jion, Shotokan'ın 47 hareketli klasik katasıdır. Adının anlamı, kökeni, karakteri ve çalışma önerisi bu rehberde.",
            "nedir": "Jion, Shotokan'ın klasik katalarından biridir. JKA el kitabı ve kulüp kaynakları kataya 47 hareket verir. Zenkutsu dachi ve kiba dachi gibi temel duruşlara dayanır. Jion, Jiin ve Jitte katalarıyla bir grup oluşturur. Üçü de aynı açılış selamıyla (sol el sağ elin üzerinde) başlar. Heian katalarıyla ortak özellikler taşır.\n\nKarakteri: JKA el kitabı katayı Buda'nın içte güç, dışta sükunet ilkesine benzetir. Martial Way de güç ile alçakgönüllülüğü birlikte ister. Teknikleri sade görünür, bu yüzden temel eksiklikleri hemen açığa çıkarır.\n\nİsim ve köken (kaynaklar çelişiyor): Stanford listesi adı \"tapınak sesi\", Martial Way ise \"sevgi ve iyilik\" diye çevirir. Adın Jion-ji adlı bir Budist tapınağıyla bağlantılı olduğu söylenir; bu adla birçok tapınak olduğu için hangisi olduğu bilinmez. Kanazawa kataların bu tapınakta geliştirilmiş olabileceğini düşünür. Bu bir tahmindir, kanıt değil. Yaratıcısı bilinmez.",
            "adimlar": [
                "Önce Heian katalarını rahat yap; Jion onlarla ortak özellikler taşır.",
                "Duruşlara odaklan, bkz. zenkutsu dachi, kiba dachi.",
                "Tamamını ancak parçalar oturduktan sonra yap. Ağrıda dur, hocana danış.",
            ],
            "sik_hatalar": [
                "Sade göründüğü için duruş ve güç kalitesini ihmal etmek.",
                "Kiba dachi'de dizlerin içe çökmesi, ayak uçlarının dışa açılması.",
            ],
            "ilgili": [
                "karate-jitte",
                "karate-heian-sandan",
                "karate-tekki-shodan",
                "karate-kiba-dachi",
            ],
        },
        "en": {
            "title": "Jion kata: what it is and how to practise it",
            "meta": "Jion is a classical 47-move Shotokan kata. Meaning of the name, origins, character and practice tips.",
            "nedir": "Jion is one of the classical Shotokan kata; the JKA manual and club sources give it 47 moves. It rests on basic stances such as zenkutsu dachi and kiba dachi. Jion, Jiin and Jitte form a group that opens with the same salute, left hand over the right. It shares features with the Heian kata.\n\nCharacter: the JKA manual compares it to the Buddhist ideal of inner strength with outward calm; Martial Way likewise asks for strength together with humility. Its techniques look simple, so it quickly exposes weak fundamentals.\n\nName and origin (sources disagree): Stanford translates the name \"temple sound\", Martial Way \"love and goodness\". It is said to be linked to a Buddhist temple called Jion-ji, but many temples share that name and which one is unknown. Kanazawa suggests the kata may have been devised there; this is speculation, not evidence. Its creator is unknown.",
            "adimlar": [
                "Be comfortable with the Heian kata first; Jion shares features with them.",
                "Work on the stances (zenkutsu dachi, kiba dachi).",
                "Link the whole kata only once the parts settle. Stop if anything hurts and ask your instructor.",
            ],
            "sik_hatalar": [
                "Neglecting stance and power quality because the kata looks simple.",
                "Kiba dachi faults: knees collapsing inward, feet turning out.",
            ],
            "ilgili": [
                "karate-jitte",
                "karate-heian-sandan",
                "karate-tekki-shodan",
                "karate-kiba-dachi",
            ],
        },
    },
}


def get_kata_content(slug: str, lang: str) -> dict | None:
    """Slug için içerik; yoksa None (sayfa eski görünümde kalır). Dil yoksa TR'ye düşer."""
    entry = CONTENT.get(slug)
    if not entry:
        return None
    return entry.get("en" if lang == "en" else "tr") or entry.get("tr")
