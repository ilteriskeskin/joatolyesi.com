"""İçerik kataloğu: branş bazlı kata/teknik kütüphanesi + 30 günlük program.

Kata kataloğu her açılışta slug üzerinden upsert edilir (idempotent) —
başlık/açıklama/branş/kind düzeltmeleri deploy ile yayılır. Video URL'leri
sahibin çekimleri veya bulunan uygun YouTube videoları hazır olana dek boş
(/admin/katas ekranından eklenir).

`kind`: "kata" (form/poomsae/kihon dizisi) veya "teknik" (tek hareket/vuruş).
/kata sayfasında branş seçilince bu iki tür ayrı sekmelerde listelenir.

Kaynaklar: ZNKR Seitei Jōdō ve Seitei Iai müfredatı, Nihon Kendō Kata,
Shintō Musō-ryū kihon seti, Saito yöntemi aiki-jo 20 suburi / aiki-ken
nana suburi, Shotokan kata/kihon, WT Taegeuk poomsae listeleri.
Kesin olmayan içerik (adım adım dökümler) buraya YAZILMAZ — TODO.md'deki
"Rehber araştırma listesi"nde tutulur.
"""

from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert as pg_insert

from app.db import async_session
from app.models import Kata, Program, ProgramDay


def _k(slug: str, title: str, en: str, tr: str, free: bool = False, kind: str = "kata") -> dict:
    item = {"slug": slug, "title_en": title, "title_tr": title,
            "description_en": en, "description_tr": tr, "is_free": free, "kind": kind}
    return item


# Aiki-jo teknik videoları (YouTube embed id'leri; PO onaylı, B-27)
AIKIJO_VIDEOS = {
    "choku-tsuki": "4hvf2N0O4PA",
    "kaeshi-tsuki": "vacznG5hNpc",
    "ushiro-tsuki": "bN_rfsWHxFo",
    "menuchi-gedan-gaeshi": "FqSPcqo4XRo",
    "shomen-uchikomi": "eoMnGUoCfKQ",
    "renzoku-uchikomi": "FnuoebP12F4",
    "hasso-gaeshi-uchi": "cEUAGWeJjbk",
    "hasso-gaeshi-tsuki": "etGPBS0MtuE",
    "katate-gedan-gaeshi": "BTEPzKVR0RE",
    "migi-nagare-gaeshi-tsuki": "N0DuCc-_HIk",
    "hidari-nagare-gaeshi-uchi": "8O4Jw0S9oQ4",
}


# --- Aiki-jo: kata + Saito yöntemi 20 suburi (teknik) ---
AIKIJO = [
    # Kata
    _k("sanjuichi-no-jo", "31 no jo kata",
       "The 31-count solo kata — the backbone of aiki-jo practice.",
       "31 sayılık solo kata — aiki-jo çalışmasının omurgası.", True),
    _k("jusan-no-jo", "13 no jo kata",
       "The 13-count solo kata; compact and rhythm-focused.",
       "13 sayılık solo kata; kompakt ve ritim odaklı.", True),
    _k("aikijo-happo-giri", "Happo giri",
       "Cutting to eight directions in sequence; works footwork and balance.",
       "8 yöne sırayla kesiş çalışması; ayak çalışması ve dengeyi geliştirir.", True),
    # Teknik — Tsuki serisi (suburi 1-5)
    _k("choku-tsuki", "Choku tsuki",
       "Straight thrust; rear hand drives, front hand aims. Target chudan.",
       "Düz dürtüş. Arka el itiş gücünü verir, ön el yönlendirir; jo koltuk altından değil "
       "göbek hizasından çıkar. Hedef: boğaz/göğüs (chudan).", True, "teknik"),
    _k("kaeshi-tsuki", "Kaeshi tsuki",
       "Turning thrust: the tip deflects, then thrusts. Drill the hand change slowly.",
       "Çevirmeli dürtüş: jo'nun ucu savuşturur gibi döner, ardından dürtüş gelir. "
       "El değişimini yavaş çalış, hızlanınca kendiliğinden oturur.", kind="teknik"),
    _k("ushiro-tsuki", "Ushiro tsuki",
       "Rear thrust — look first, then rotate the hips.",
       "Arkaya dürtüş. Önce başını çevirip bak, sonra kalçayı döndürerek dürt.", kind="teknik"),
    _k("tsuki-gedan-gaeshi", "Tsuki gedan gaeshi",
       "Thrust then low sweep at knee height; power from the torso, not the arms.",
       "Dürtüş + alçak süpürme: jo'nun arka ucu diz/ayak bileği seviyesine döner. "
       "Dizlerini kır, süpürmeyi kolla değil gövdeyle yap.", kind="teknik"),
    _k("tsuki-jodan-gaeshi", "Tsuki jodan gaeshi uchi",
       "Thrust, high turn, overhead strike — practise in three parts.",
       "Dürtüş + yukarı çevirip tepeden vuruş. Üç parçaya bölüp (tsuki / çevirme / uchi) "
       "ayrı ayrı çalış.", kind="teknik"),
    # Teknik — Uchikomi serisi (suburi 6-10)
    _k("shomen-uchikomi", "Shomen uchikomi",
       "Overhead centre strike; finish with the tip at eye level.",
       "Tepeden merkez vuruş. Jo başın üstünde tam açılır, bitişte uç göz hizasında durur.",
       True, "teknik"),
    _k("renzoku-uchikomi", "Renzoku uchikomi",
       "Continuous alternating strikes — a rhythm drill.",
       "Ardışık vuruş: sol-sağ el değişimiyle kesintisiz shomen. Ritim çalışmasıdır — "
       "metronom gibi 20 tekrar.", kind="teknik"),
    _k("menuchi-gedan-gaeshi", "Men uchi gedan gaeshi",
       "Head strike flowing into a low sweep on the same step.",
       "Baş vuruşu + alçak karşılık. Vuruştan sonra geri çekilme yok; aynı adımda alçak "
       "süpürme gelir.", kind="teknik"),
    _k("menuchi-ushiro-tsuki", "Men uchi ushiro tsuki",
       "Head strike forward, thrust to the rear — two-opponent assumption.",
       "Baş vuruşu + arkaya dürtüş: önde ve arkada iki hasım varsayımı. Omuz üzerinden "
       "bakışı unutma.", kind="teknik"),
    _k("gyaku-yokomen-ushiro-tsuki", "Gyaku yokomen ushiro tsuki",
       "Reverse side strike to the temple, then rear thrust.",
       "Ters yandan şakak vuruşu + arkaya dürtüş. Bileğin esnekliğini test eder; ağır ve "
       "geniş başla.", kind="teknik"),
    # Teknik — Katate serisi (suburi 11-13)
    _k("katate-gedan-gaeshi", "Katate gedan gaeshi",
       "One-handed low sweep; mind the wrist load.",
       "Tek elle alçak süpürme; jo'nun ağırlığını tek bilek taşır. Bilek ağrırsa tempoyu "
       "düşür, sayıyı artırma.", kind="teknik"),
    _k("katate-toma-uchi", "Katate toma uchi",
       "One-handed long-range strike from the very end of the jo.",
       "Tek elle uzun menzil vuruşu: jo'nun en ucundan tutulur, menzil maksimuma çıkar. "
       "Aiki-jo'nun imza hareketi.", kind="teknik"),
    _k("katate-hachi-no-ji", "Katate hachi no ji gaeshi",
       "One-handed figure-eight — the basis of jo spinning.",
       "Tek elle 8 çizme: jo önde yatay 8 (∞) çizer. Bilek gevşek, dirsek sabit; jo spin "
       "çalışmasının temelidir.", kind="teknik"),
    # Teknik — Hasso gaeshi serisi (suburi 14-18)
    _k("hasso-gaeshi-uchi", "Hasso gaeshi uchi",
       "Turn the jo up to hasso at the shoulder, strike from there.",
       "Jo dikeyde omuz hizasına döner (hasso), oradan vuruş. Dönüş sırasında jo yüzüne "
       "çarpmasın diye dirsekleri açık tut.", kind="teknik"),
    _k("hasso-gaeshi-tsuki", "Hasso gaeshi tsuki",
       "Thrust from hasso.", "Hasso'dan dürtüş.", kind="teknik"),
    _k("hasso-gaeshi-ushiro-tsuki", "Hasso gaeshi ushiro tsuki",
       "Rear thrust from hasso.", "Hasso'dan arkaya dürtüş.", kind="teknik"),
    _k("hasso-gaeshi-ushiro-uchi", "Hasso gaeshi ushiro uchi",
       "Rear strike from hasso.", "Hasso'dan arkaya vuruş.", kind="teknik"),
    _k("hasso-gaeshi-ushiro-barai", "Hasso gaeshi ushiro barai",
       "Rear sweep from hasso — impossible without hip rotation.",
       "Hasso'dan arkaya süpürme — serinin en tekniklisi; kalça dönüşü olmadan yapılamaz.",
       kind="teknik"),
    # Teknik — Nagare gaeshi (suburi 19-20)
    _k("hidari-nagare-gaeshi-uchi", "Hidari nagare gaeshi uchi",
       "Flowing left deflection merging into a strike.",
       "Sola akan çevirme + vuruş: savuşturma ve karşılık tek harekette erir. 31'li "
       "katanın 5. bölümünün temelidir.", kind="teknik"),
    _k("migi-nagare-gaeshi-tsuki", "Migi nagare gaeshi tsuki",
       "Flowing right deflection into a thrust; chains into freestyle work.",
       "Sağa akan çevirme + dürtüş. İki nagare'yi art arda bağlayıp 'akış turu' olarak "
       "çalışmak jo freestyle'ın kapısını açar.", kind="teknik"),
]

# --- Aiki-ken (bokken): kata + nana suburi & kamae (teknik) ---
BOKKEN = [
    # Kata
    _k("bokken-happo-giri", "Happo giri",
       "Shomen cuts to eight directions; feet turn first, sword follows.",
       "8 yöne shomen kesişi. Her dönüşte ayaklar önce, kılıç sonra; kesişler aynı "
       "yükseklikte bitmeli.", True),
    _k("bokken-kumitachi", "Kumitachi 1-5 (solo hali)",
       "The five paired sword forms; practise the attacking side solo as shadow work, "
       "keeping the pauses.",
       "Beş eşli kılıç formu. Partner yokken her formun uchitachi (saldıran) tarafını "
       "gölge olarak çalış: mesafeyi zihninde kur, duraklamaları koru."),
    # Teknik — 7 suburi
    _k("bokken-shomen-suburi", "Aiki-ken suburi 1 — Ichi no suburi",
       "A single, straight shomen cut (a vertical cut from overhead down), made from hanmi stance.",
       "Hanmi duruştan tek, düz shomen kesişi (tepeden aşağı dikey kesiş).", True, "teknik"),
    _k("aiki-ken-suburi-2", "Aiki-ken suburi 2 — Ni no suburi",
       "Step back with the right foot as the sword rises overhead; then step forward with a straight shomen cut.",
       "Sağ ayakla geri adım atarken kılıç başın üstüne kalkar; ardından öne adımla düz "
       "shomen kesişi.", kind="teknik"),
    _k("aiki-ken-suburi-3", "Aiki-ken suburi 3 — San no suburi",
       "Step back, raise the sword and lower it to the right side at thigh height "
       "(waki gamae); step forward with a shomen cut. Some dojos (e.g. Aikido Australia) "
       "teach this suburi to gedan on the step back; follow your teacher's line.",
       "Geri adımda kılıç kaldırılıp sağ yana, uyluk hizasına (waki gamae) indirilir; öne "
       "adımla shomen kesişi. Bazı dojolar (ör. Aikido Australia) bu suburi'yi gedan'a geri "
       "adımla öğretir; hocanın çizgisini izle.", kind="teknik"),
    _k("aiki-ken-suburi-4", "Aiki-ken suburi 4 — Yon no suburi",
       "Advancing, switching between right and left stance, with continuous shomen cuts.",
       "İlerlerken sağ-sol duruş değiştirerek art arda shomen kesişi.", kind="teknik"),
    _k("aiki-ken-suburi-5", "Aiki-ken suburi 5 — Go no suburi",
       "Advancing, alternating right and left diagonal cuts aimed at the side of the head.",
       "İlerlerken sağa ve sola dönüşümlü, başın yanına yönelen çapraz kesişler.",
       kind="teknik"),
    _k("aiki-ken-suburi-6", "Aiki-ken suburi 6 — Roku no suburi",
       "A thrust (tsuki) after every cut, repeated alternately on the right and left side.",
       "Her kesişin ardından tsuki; sağ ve sol tarafta dönüşümlü tekrarlanır.",
       kind="teknik"),
    _k("aiki-ken-suburi-7", "Aiki-ken suburi 7 — Shichi (nana) no suburi",
       "Cut in the right stance, then step forward and thrust (tsuki) in the left stance; "
       "repeated while advancing.",
       "Sağ duruşta kesiş, ardından öne adımla sol duruşta tsuki; tekrarlanarak ilerlenir.",
       kind="teknik"),
    # Teknik — Kamae
    _k("bokken-kamae-seigan", "Seigan / Chudan no kamae",
       "The basic guard — tip at the opponent's throat.",
       "Temel duruş: kılıcın ucu rakibin boğazına. Bütün suburi buradan başlar, buraya "
       "döner.", kind="teknik"),
    _k("bokken-kamae-jodan", "Jodan no kamae",
       "Sword overhead, ready to strike.",
       "Kılıç başın üstünde, saldırıya hazır. Dirsekler kulakları kapatmaz; koltuk altı "
       "açık.", kind="teknik"),
    _k("bokken-kamae-hasso", "Hasso no kamae",
       "Vertical sword at the shoulder — an observing posture.",
       "Kılıç dik, tsuba omuz hizasında. Bekleme ve gözlem duruşu.", kind="teknik"),
    _k("bokken-kamae-waki", "Waki gamae",
       "Sword hidden behind — striking 'from nowhere'.",
       "Kılıç arkada gizli, uzunluğu göstermez. Kesişi 'yoktan' başlatma çalışması.",
       kind="teknik"),
    _k("bokken-kamae-gedan", "Gedan no kamae",
       "Tip low — an inviting guard from which rising deflections grow.",
       "Uç aşağıda, davet duruşu. Buradan yukarı savuşturma (suriage) doğar.",
       kind="teknik"),
]

# --- ZNKR Seitei Jōdō: 12 kata + 12 kihon (teknik) ---
JODO = [
    # Kata
    _k("jodo-tsukizue", "Tsukizue",
       "Seitei Jōdō kata 1 — 'leaning on the staff'; opens the set.",
       "Seitei Jōdō kata 1 — 'bastona dayanma'; seriyi açar.", True),
    _k("jodo-suigetsu", "Suigetsu",
       "Seitei Jōdō kata 2 — thrust to the solar plexus (suigetsu).",
       "Seitei Jōdō kata 2 — güneş sinirağına (suigetsu) saplama."),
    _k("jodo-hissage", "Hissage",
       "Seitei Jōdō kata 3 — the jo held hidden, drawn at the last moment.",
       "Seitei Jōdō kata 3 — jo gizli tutulur, son anda çıkar."),
    _k("jodo-shamen", "Shamen",
       "Seitei Jōdō kata 4 — strike to the side of the head.",
       "Seitei Jōdō kata 4 — başın yan tarafına vuruş."),
    _k("jodo-sakan", "Sakan",
       "Seitei Jōdō kata 5 — controlling the sword from the left side.",
       "Seitei Jōdō kata 5 — kılıcı sol taraftan kontrol etme."),
    _k("jodo-monomi", "Monomi",
       "Seitei Jōdō kata 6 — 'the lookout'; watching, then intercepting.",
       "Seitei Jōdō kata 6 — 'gözcü'; izleyip araya girme."),
    _k("jodo-kasumi", "Kasumi",
       "Seitei Jōdō kata 7 — 'mist'; deceptive covering movement.",
       "Seitei Jōdō kata 7 — 'sis'; yanıltıcı örtme hareketi."),
    _k("jodo-tachi-otoshi", "Tachi otoshi",
       "Seitei Jōdō kata 8 — dropping the sword with a strike.",
       "Seitei Jōdō kata 8 — vuruşla kılıcı düşürme."),
    _k("jodo-rai-uchi", "Rai uchi",
       "Seitei Jōdō kata 9 — 'thunder strike'; from the chūdan series.",
       "Seitei Jōdō kata 9 — 'gök gürültüsü vuruşu'; chūdan serisinden."),
    _k("jodo-seigan", "Seigan",
       "Seitei Jōdō kata 10 — thrust toward the eyes from chūdan.",
       "Seitei Jōdō kata 10 — chūdan'dan gözlere doğru saplama."),
    _k("jodo-midare-dome", "Midare dome",
       "Seitei Jōdō kata 11 — 'stopping the disorder'; complex exchanges.",
       "Seitei Jōdō kata 11 — 'karmaşayı durdurma'; yoğun değişimler."),
    _k("jodo-ran-ai", "Ran ai",
       "Seitei Jōdō kata 12 — the longest kata of the set; closes the series.",
       "Seitei Jōdō kata 12 — setin en uzun kataı; seriyi kapatır."),
    # Teknik — 12 kihon
    _k("jodo-kihon-honte-uchi", "Honte uchi",
       "Basic strike with the standard grip.",
       "Normal tutuşla temel vuruş — jodonun shomen'i. Bitişte jo'nun ucu rakibin "
       "şakağını gösterir.", True, "teknik"),
    _k("jodo-kihon-gyakute-uchi", "Gyakute uchi",
       "Strike with the reversed grip — both ends are weapons.",
       "Ters tutuşla vuruş; jo'nun iki ucu da silahtır fikrini öğretir.", kind="teknik"),
    _k("jodo-kihon-hikiotoshi-uchi", "Hiki otoshi uchi",
       "The signature technique: sliding strike that drops the sword.",
       "Kılıcı aşağı düşüren vuruş: jo kılıcın yan yüzüne kayarak iner. Jodonun imza "
       "tekniği.", kind="teknik"),
    _k("jodo-kihon-kaeshi-tsuki", "Kaeshi tsuki",
       "Turning thrust to the throat.",
       "Çevirmeli dürtüş: savuşturmadan dönerek boğaza.", kind="teknik"),
    _k("jodo-kihon-gyakute-tsuki", "Gyakute tsuki",
       "Reversed-grip thrust.", "Ters tutuşla dürtüş.", kind="teknik"),
    _k("jodo-kihon-maki-otoshi", "Maki otoshi",
       "Spiral wrap that drops the sword — angle over speed.",
       "Kılıcı sarıp düşürme: jo kılıca spiral sarılır. Yavaş çalış; hız değil açı iş "
       "yapar.", kind="teknik"),
    _k("jodo-kihon-kuritsuke", "Kuri tsuke",
       "Pinning sword and hands downward.",
       "Kılıcı ve elleri yere doğru kilitleme.", kind="teknik"),
    _k("jodo-kihon-kurihanashi", "Kuri hanashi",
       "Pinning then casting away.",
       "Kilitleyip fırlatma: kuri tsuke'nin devamı.", kind="teknik"),
    _k("jodo-kihon-taiatari", "Tai atari",
       "Body check through the jo.",
       "Beden çarpması: jo üzerinden gövdeyle itiş.", kind="teknik"),
    _k("jodo-kihon-tsukihazushi", "Tsuki hazushi uchi",
       "Evading a thrust into a strike.",
       "Dürtüşü savuşturup vuruş.", kind="teknik"),
    _k("jodo-kihon-dobarai", "Dou barai uchi",
       "Parrying a torso cut into a strike.",
       "Gövde süpürmesini savuşturup vuruş.", kind="teknik"),
    _k("jodo-kihon-taihazushi", "Tai hazushi uchi",
       "Off-line evasion merging into a strike.",
       "Bedeni hattan çıkarıp vuruş: sabaki + uchi tek harekette.", kind="teknik"),
]


# --- Kenjutsu: okul kataları hakkında (kata, bilgilendirici) + temel kesişler/kamae (teknik) ---
KENJUTSU = [
    _k("ken-okul-katalari", "Okul kataları hakkında",
       "Kenjutsu kata are school-specific; without a school, invest in cut quality or "
       "use the standardised Iaido/Kendo kata.",
       "Kenjutsu kataları okula özgüdür (ör. Katori Shinto-ryu'nun Omote no Tachi'si). "
       "Okula bağlı değilsen kata taklidi yerine kesiş kalitesine yatırım yap; Iaido "
       "veya Kendo kataları standartlaştırılmış alternatiflerdir.", True),
    _k("ken-shomen-giri", "Shomen giri",
       "Vertical centre cut braked by the core, not the wrists.",
       "Dikey merkez kesiş: tepeden başlar, chudan'da durur. Kesişin freni bilek değil "
       "karın kasıdır.", True, "teknik"),
    _k("ken-kesa-giri", "Kesa giri",
       "Diagonal cut along the monk's-robe line, both sides equally.",
       "Omuzdan çapraza (keşiş cübbesi hattı) kesiş. Sağ ve sol kesa'yı eşit çalış — "
       "herkesin zayıf tarafı vardır.", kind="teknik"),
    _k("ken-gyaku-kesa", "Gyaku kesa giri",
       "Rising reverse diagonal cut.",
       "Aşağıdan yukarı ters çapraz kesiş.", kind="teknik"),
    _k("ken-do-giri", "Do giri (yoko ichimonji)",
       "Horizontal torso cut driven by the hips.",
       "Yatay gövde kesişi; kalça dönüşüyle atılır.", kind="teknik"),
    _k("ken-tsuki", "Tsuki",
       "Thrust to the throat — line over power.",
       "Boğaza dürtüş; kesişten daha az kuvvet, daha çok hat ister.", kind="teknik"),
    _k("ken-kamae", "Beş kamae",
       "The five guards (see Bokken); names and angles vary by school.",
       "Chudan, jodan, gedan, hasso, waki — açıklamalar Bokken bölümünde; kenjutsu'da "
       "okullara göre isim ve açı değişir.", kind="teknik"),
    _k("ken-suburi-rutini", "Suburi rutini",
       "30 vertical, 20+20 diagonal, 10+10 horizontal, 20 thrusts; check form in a "
       "mirror weekly.",
       "Kiri oroshi 30, kesa giri 20+20, do giri 10+10, tsuki 20. Ayna karşısında "
       "haftada bir form kontrolü yap.", kind="teknik"),
]

# --- Kendo: Nihon Kendō Kata (kata) + vuruşlar/suburi/ayak çalışması (teknik) ---
KENDO = [
    _k(f"kendo-kata-{i}", f"Nihon Kendō Kata {i} ({name})",
       f"Kendō kata {i} — tachi (long sword) form, uchidachi vs shidachi.",
       f"Kendō kata {i} — tachi (uzun kılıç) formu, uchidachi–shidachi.", i == 1)
    for i, name in [(1, "Ipponme"), (2, "Nihonme"), (3, "Sanbonme"),
                    (4, "Yonhonme"), (5, "Gohonme"), (6, "Ropponme"), (7, "Nanahonme")]
] + [
    _k(f"kendo-kodachi-{i}", f"Kodachi Kata {i}",
       f"Kendō kodachi kata {i} — short sword against long sword.",
       f"Kendō kodachi kata {i} — uzun kılıca karşı kısa kılıç.")
    for i in (1, 2, 3)
] + [
    # Teknik — 4 datotsu
    _k("kendo-men", "Men uchi",
       "Strike to the head — the first of kendo's four target strikes.",
       "Kafaya vuruş — kendonun dört hedef vuruşunun ilki.", True, "teknik"),
    _k("kendo-kote", "Kote uchi",
       "Strike to the wrist.", "Bileğe vuruş.", kind="teknik"),
    _k("kendo-do", "Do uchi",
       "Strike to the trunk.", "Gövdeye vuruş.", kind="teknik"),
    _k("kendo-tsuki", "Tsuki",
       "Thrust to the throat guard.", "Boğaz korumasına saplama.", kind="teknik"),
    # Teknik — suburi
    _k("kendo-joge-buri", "Joge buri",
       "Large full swings opening the shoulders.",
       "Büyük tam kesiş: kılıç kuyruk sokumuna değecek kadar geri, öne tam uzanım. "
       "Omuz açma egzersizi.", kind="teknik"),
    _k("kendo-shomen-suburi", "Shomen suburi",
       "Centre cuts finishing at men height.",
       "Men hizasında biten merkez kesiş; kendonun ekmek teknesi. Sayarak, nefesle: 30 "
       "tekrar.", kind="teknik"),
    _k("kendo-sayu-men", "Sayu men",
       "Alternating diagonal men cuts.",
       "Sağ-sol çapraz men kesişleri; 45° hat.", kind="teknik"),
    _k("kendo-haya-suburi", "Haya suburi",
       "Jumping fast suburi — the conditioning benchmark.",
       "Sıçramalı hızlı suburi: ileri-geri okuri ashi ile kesintisiz shomen. Kondisyonun "
       "ölçüsü — 20'den başla, 50'ye çık.", kind="teknik"),
    # Teknik — ashi sabaki + kirikaeshi
    _k("kendo-okuri-ashi", "Okuri ashi",
       "The sliding step underlying all kendo movement.",
       "Kayan adım: ön ayak gider, arka ayak takip eder, topuklar hafif havada.",
       kind="teknik"),
    _k("kendo-fumikomi", "Fumikomi",
       "The stamping step at the moment of the strike.",
       "Vuruş anındaki sert basış; ayak tabanı düz iner. Yumuşak zeminde çalış, eklem "
       "koru.", kind="teknik"),
    _k("kendo-kirikaeshi", "Kirikaeshi (solo)",
       "Shomen + nine alternating men + shomen; solo it is a breath-and-rhythm drill.",
       "Shomen + 9 sayu men + shomen dizisi. Partner/makiwara yoksa havaya, mesafeyi "
       "hayal ederek — nefes ve ritim çalışmasıdır.", kind="teknik"),
]

# --- ZNKR Seitei Iai: 12 kata + dört faz / destek çalışmaları (teknik) ---
IAIDO = [
    _k("iaido-mae", "Mae",
       "Seitei Iai kata 1 — draw and cut against an opponent in front, from seiza.",
       "Seitei Iai kata 1 — seiza'dan öndeki rakibe çekiş ve kesiş.", True),
    _k("iaido-ushiro", "Ushiro",
       "Seitei Iai kata 2 — turning draw against an opponent behind.",
       "Seitei Iai kata 2 — arkadaki rakibe dönerek çekiş."),
    _k("iaido-ukenagashi", "Ukenagashi",
       "Seitei Iai kata 3 — flowing parry that turns into a cut.",
       "Seitei Iai kata 3 — kesişe dönüşen akışkan savuşturma."),
    _k("iaido-tsuka-ate", "Tsuka-ate",
       "Seitei Iai kata 4 — strike with the hilt, then cut; from tatehiza.",
       "Seitei Iai kata 4 — kabzayla vuruş, ardından kesiş; tatehiza'dan."),
    _k("iaido-kesagiri", "Kesagiri",
       "Seitei Iai kata 5 — rising and descending diagonal cuts.",
       "Seitei Iai kata 5 — yükselen ve inen çapraz kesişler."),
    _k("iaido-morote-tsuki", "Morote-tsuki",
       "Seitei Iai kata 6 — two-handed thrust between cuts.",
       "Seitei Iai kata 6 — kesişler arasında çift el saplama."),
    _k("iaido-sanpogiri", "Sanpōgiri",
       "Seitei Iai kata 7 — cutting three opponents in three directions.",
       "Seitei Iai kata 7 — üç yöndeki üç rakibe kesiş."),
    _k("iaido-ganmen-ate", "Ganmen-ate",
       "Seitei Iai kata 8 — strike to the face with the hilt, thrust behind.",
       "Seitei Iai kata 8 — kabzayla yüze vuruş, arkaya saplama."),
    _k("iaido-soete-tsuki", "Soete-tsuki",
       "Seitei Iai kata 9 — supported thrust with the hand on the blade.",
       "Seitei Iai kata 9 — el namlu üzerinde destekli saplama."),
    _k("iaido-shihogiri", "Shihōgiri",
       "Seitei Iai kata 10 — cutting four opponents in four directions.",
       "Seitei Iai kata 10 — dört yöndeki dört rakibe kesiş."),
    _k("iaido-sogiri", "Sōgiri",
       "Seitei Iai kata 11 — series of five complete cuts.",
       "Seitei Iai kata 11 — beş tam kesişten oluşan seri."),
    _k("iaido-nukiuchi", "Nukiuchi",
       "Seitei Iai kata 12 — sudden draw-and-cut; closes the set.",
       "Seitei Iai kata 12 — ani çekiş-kesiş; seti kapatır."),
    # Teknik — dört faz
    _k("iaido-nukitsuke", "Nukitsuke",
       "The draw that cuts; half the speed is the scabbard pulling back.",
       "Çekişle kesiş: kılıç kılıftan çıkarken kesmeye başlar; saya biki (kılıfın geri "
       "çekilmesi) hızın yarısıdır.", True, "teknik"),
    _k("iaido-kirioroshi", "Kirioroshi",
       "The main descending cut.",
       "Esas kesiş: tam yukarı açılım, merkezden aşağı. Bokken suburi'siyle aynı "
       "mekanik.", kind="teknik"),
    _k("iaido-chiburi", "Chiburi",
       "Shaking the blood off — a zanshin phase, never rushed.",
       "Kanı silkme: büyük dairesel (o-chiburi) veya yana küçük (yoko chiburi). Acele "
       "edilmez — zanshin fazıdır.", kind="teknik"),
    _k("iaido-noto", "Noto",
       "Re-sheathing without looking; slow noto is the hard one.",
       "Kılıfa koyuş: gözler rakipte, el kılıfın ağzını bulur. Yavaş noto, hızlı "
       "noto'dan zordur ve daha değerlidir.", kind="teknik"),
    _k("iaido-seiza-kalkis", "Seiza / tate hiza kalkışları",
       "Rising from seiza in one motion, 10 reps daily.",
       "Diz üstünden tek harekette kalkış; günde 10 tekrar dizleri katalara "
       "hazırlar.", kind="teknik"),
    _k("iaido-bokken-suburi", "Suburi (bokken)",
       "Cut mechanics with a bokken when no iaito is available.",
       "Iaito yoksa kirioroshi'yi bokken ile çalış: 30 merkez, 20 kesa.", kind="teknik"),
]

# --- Aikido: klasik solo kata yok — tai sabaki, ukemi, saldırılar, prensipler (teknik) ---
AIKIDO = [
    # Teknik — tai sabaki
    _k("aikido-irimi", "Irimi",
       "Entering straight past the line of attack.",
       "Girme: saldırı hattının içine, rakibin arkasına doğru tek düz adım. Solo "
       "çalışmada bir duvar köşesini rakip say, hattın dışına gir.", True, "teknik"),
    _k("aikido-tenkan", "Tenkan",
       "Pivot 180° around the front foot.",
       "Dönme: ön ayak sabit, arka ayak 180° süpürür. Günde 20 tekrar — dönüş sonunda "
       "omuzlar ve kalça aynı yöne bakmalı.", kind="teknik"),
    _k("aikido-irimi-tenkan", "Irimi-tenkan",
       "Enter then pivot — aikido's fundamental 'walk'.",
       "İkisinin birleşimi: gir + dön. Aikidonun 'yürüyüşü' budur; müzikle ritmik "
       "çalışmak dengeyi hızla geliştirir.", kind="teknik"),
    _k("aikido-shikko", "Shikko",
       "Knee walking — the base of seated techniques.",
       "Diz üstü yürüyüş. Suwariwaza'nın temeli; 2×dojo boyu gidiş-dönüş dizleri ve "
       "kalça hareketini açar.", kind="teknik"),
    # Teknik — ukemi
    _k("aikido-mae-ukemi", "Mae ukemi (öne yuvarlanma)",
       "Forward roll along the arm and across the back.",
       "Öne yuvarlanma: kol yay olur, temas noktası el kenarından omuza, çapraz sırt "
       "üzerinden kalk. Yumuşak zeminde günde 10 tekrar.", True, "teknik"),
    _k("aikido-ushiro-ukemi", "Ushiro ukemi (geriye)",
       "Backward roll — progress from sitting to standing.",
       "Geriye yuvarlanma: çene göğüste, sırt yuvarlak. Önce oturuştan, sonra "
       "çömelmeden, en son ayakta başlayarak ilerle.", kind="teknik"),
    _k("aikido-yoko-ukemi", "Yoko ukemi (yana)",
       "Side breakfall — arm and leg strike together.",
       "Yana düşüş: kol ve bacak aynı anda yere vurur, baş asla değmez.", kind="teknik"),
    # Teknik — temel el saldırıları
    _k("aikido-shomen-uchi", "Shomen uchi",
       "Overhead strike with the hand blade; same mechanics as a sword cut.",
       "Tepeden el kılıcıyla (tegatana) merkez vuruş. Kılıç kesişiyle aynı mekanik — "
       "bokken suburi'si bunu doğrudan besler.", kind="teknik"),
    _k("aikido-yokomen-uchi", "Yokomen uchi",
       "Diagonal strike to the temple.",
       "Şakağa diyagonal vuruş. Omuzdan değil kalçadan başlar.", kind="teknik"),
    _k("aikido-tsuki", "Tsuki",
       "Straight punch to the abdomen, stepping in.",
       "Karına düz yumruk. Aikido tsuki'si adımla birlikte gelir; yerinde yumruk atma.",
       kind="teknik"),
    # Teknik — prensipler / atışlar
    _k("aikido-ikkyo", "Ikkyo",
       "First principle — arm pin through the elbow.",
       "Birinci prensip: dirsek kontrolü. Solo: ikkyo undo — kollar merkezden yukarı "
       "yay çizer, 20 tekrar.", kind="teknik"),
    _k("aikido-nikyo", "Nikyo",
       "Second principle — wrist turn that takes the balance.",
       "İkinci prensip — dengeyi bozan bilek kilidi.", kind="teknik"),
    _k("aikido-sankyo", "Sankyo",
       "Third principle — spiral wrist control.",
       "Üçüncü prensip — spiral bilek kontrolü.", kind="teknik"),
    _k("aikido-yonkyo", "Yonkyo",
       "Fourth principle — pressure control on the forearm.",
       "Dördüncü prensip — ön kola baskı kontrolü.", kind="teknik"),
    _k("aikido-gokyo", "Gokyo",
       "Fifth principle — pin used against weapon attacks.",
       "Beşinci prensip — silahlı saldırılara karşı sabitleme.", kind="teknik"),
    _k("aikido-shiho-nage", "Shiho nage",
       "Four-direction throw; drill the footwork with a bokken.",
       "Dört yön fırlatması: kılıç kesişinin atışa dönmüş hali. Solo: bokken ile 4 "
       "yöne kesiş yaparak ayak düzenini otur.", kind="teknik"),
    _k("aikido-irimi-nage", "Irimi nage",
       "Entering throw — moving through the attack line.",
       "Girerek fırlatma — saldırı hattının içinden geçiş.", kind="teknik"),
    _k("aikido-kote-gaeshi", "Kote gaeshi",
       "Outward wrist-turn throw; the tai sabaki patterns are 80% of the throw.",
       "Bileği dışa çevirerek fırlatma. Eşsiz çalışılamaz ama tai sabaki kalıpları "
       "(tenkan + kesiş) atışın %80'idir.", kind="teknik"),
    _k("aikido-kaiten-nage", "Kaiten nage",
       "Rotary throw.", "Dairesel fırlatma.", kind="teknik"),
    _k("aikido-tenchi-nage", "Tenchi nage",
       "Heaven-and-earth throw — one hand high, one low.",
       "Gök-yer fırlatması — bir el yukarı, bir el aşağı.", kind="teknik"),
    _k("aikido-koshi-nage", "Koshi nage",
       "Hip throw.", "Kalça fırlatması.", kind="teknik"),
    _k("aikido-kokyu-nage", "Kokyu nage",
       "Breath throw — off-balance and cast without a joint lock; the umbrella term for "
       "a whole family of throws with no single fixed form.",
       "Nefes fırlatması: eklem kilidi olmadan dengeyi bozup savurma. Tek bir sabit "
       "formu yoktur — bir çok atışın şemsiye adıdır.", kind="teknik"),
    _k("aikido-kokyu-ho", "Kokyu-ho (kokyu dosa)",
       "Seated power-extension exercise: unbalance a two-hand grip using the centre, "
       "not arm strength — distinct from the kokyu-nage throw.",
       "Oturarak güç açma egzersizi: suwariwaza'da iki elden tutuşu kol gücüyle değil "
       "merkezden dengeyi bozarak çöz. Kokyu-nage atışından farklıdır — bu bir egzersizdir.",
       kind="teknik"),
    _k("aikido-juji-nage", "Juji nage (juji garami)",
       "Cross-arm throw — the arms are locked into an X shape before the throw.",
       "Çapraz kol fırlatması: atmadan önce kollar X şeklinde kilitlenir; juji-garami "
       "olarak da bilinir.", kind="teknik"),
    _k("aikido-sumi-otoshi", "Sumi otoshi",
       "Corner drop — off-balance straight back into the rear corner; deceptively "
       "simple, easy to muscle instead of blend.",
       "Köşe düşürmesi: rakibi arka köşesine doğru dengeyi bozarak düşür. Basit "
       "görünür ama kaba kuvvetle yapılırsa yozlaşır — kalça değil dengeyle çalış.",
       kind="teknik"),
]

# --- Karate (Shotokan): kata + duruş/yumruk/blok/tekme (teknik) ---
KARATE = [
    # Kata
    _k("karate-taikyoku-shodan", "Taikyoku Shodan",
       "First kata: only gedan barai and oi tsuki on an H-shaped embusen, 20 moves. "
       "The cleanest way to learn turns.",
       "İlk kata: yalnız gedan barai + oi tsuki, H şeklinde embusen (zemin deseni) "
       "üzerinde 20 hareket. Dönüşleri öğrenmenin en temiz yolu.", True),
    _k("karate-heian-shodan", "Heian Shodan",
       "21 moves adding age uke, shuto uke and kokutsu dachi.",
       "21 hareket: gedan barai, age uke, oi tsuki, shuto uke ve kokutsu dachi "
       "tanıtılır. Taikyoku'nun üstüne yalnızca birkaç yeni teknik koyar.", True),
    _k("karate-heian-nidan", "Heian Nidan",
       "26 moves introducing side kick + backfist and nukite.",
       "26 hareket: haiwan uke, yoko geri + uraken kombinasyonu, mae geri ve nukite. "
       "Yan tekme dengesi bu katada kurulur."),
    _k("karate-heian-sandan", "Heian Sandan",
       "20 moves: paired uchi uke, elbows in kiba dachi.",
       "20 hareket: uchi uke çiftleri, kiba dachi'de dirsekler."),
    _k("karate-heian-yondan", "Heian Yondan",
       "27 moves — the most athletic of the series.",
       "27 hareket: kakiwake uke, mae geri-uraken hızlı kombinasyonu, hiza geri (diz). "
       "Serinin en atletik katası."),
    _k("karate-heian-godan", "Heian Godan",
       "23 moves with the jump — the series finale.",
       "23 hareket: mizu nagare kamae, sıçrama (tobi). Heian serisinin finali."),
    _k("karate-tekki-shodan", "Tekki Shodan",
       "29 moves entirely in horse stance on a single line — ideal for small spaces.",
       "29 hareket, tamamı kiba dachi'de ve tek çizgi üzerinde (I embusen). Kalça gücü "
       "ve alt beden dayanıklılığı katası; dar alanda bile çalışılır."),
    _k("karate-bassai-dai", "Bassai Dai",
       "'To storm a fortress' — powerful hip-driven blocks and strikes.",
       "'Kaleyi yarma' — kalçadan güç alan bloklar ve vuruşlar."),
    _k("karate-kanku-dai", "Kanku Dai",
       "'Viewing the sky' — the longest of the core Shotokan kata.",
       "'Göğe bakış' — temel Shotokan katalarının en uzunu."),
    _k("karate-enpi", "Enpi",
       "'Flying swallow' — quick level changes and darting movement.",
       "'Uçan kırlangıç' — hızlı seviye değişimleri ve atak hareket."),
    _k("karate-jion", "Jion",
       "Temple-named kata — solid stances and classical techniques.",
       "Tapınak adını taşıyan kata — sağlam duruşlar, klasik teknikler."),
    _k("karate-jitte", "Jitte",
       "'Ten hands' — defence-oriented kata built around blocking a staff (bo) attack.",
       "'On el' — bir sopa (bo) saldırısına karşı savunmayı esas alan blok ağırlıklı kata."),
    _k("karate-bassai-sho", "Bassai Sho",
       "Companion to Bassai Dai — same 'storming a fortress' theme, lighter and faster.",
       "Bassai Dai'nin eşi — aynı 'kaleyi yarma' teması, daha hafif ve hızlı."),
    _k("karate-gankaku", "Gankaku",
       "'Crane on a rock' — one-legged stances testing balance, formerly known as Chinto.",
       "'Kayadaki turna' — dengeyi sınayan tek ayak duruşları; eski adı Chinto."),
    _k("karate-hangetsu", "Hangetsu",
       "'Half moon' — slow breathing kata in a deep hangetsu-dachi, tension over speed.",
       "'Yarım ay' — derin hangetsu-dachi'de yavaş nefesli kata; hız yerine gerilim."),
    # Teknik — dachi
    _k("karate-zenkutsu-dachi", "Zenkutsu dachi",
       "Front stance, 60% weight forward.",
       "Öne eğilimli duruş: ön diz bükük (dizden ayak ucu görünmez), arka bacak "
       "gergin, kalça öne dönük. Ağırlık %60 önde.", True, "teknik"),
    _k("karate-kokutsu-dachi", "Kokutsu dachi",
       "Back stance, 70% rear — home of shuto uke.",
       "Geriye eğilimli duruş: ağırlık %70 arkada, ayaklar L şeklinde. Shuto uke'nin "
       "evi.", kind="teknik"),
    _k("karate-kiba-dachi", "Kiba dachi",
       "Horse stance; hold one minute as a first goal.",
       "Binici duruşu: ayaklar paralel, iki omuz genişliği, dizler dışa. 1 dk sabit "
       "durabilmek ilk hedef.", kind="teknik"),
    # Teknik — tsuki/uchi
    _k("karate-choku-tsuki", "Choku tsuki",
       "Straight punch; power comes from the retracting hand.",
       "Düz yumruk: yumruk kalçadan döner (hikite), son çeyrekte pronasyon. Karşı el "
       "kalçaya aynı hızla çekilir — güç oradadır.", kind="teknik"),
    _k("karate-oi-tsuki", "Oi tsuki",
       "Stepping punch — foot and fist finish together.",
       "Adımlı yumruk: adımın ayak basışıyla yumruk aynı anda biter (kime).",
       kind="teknik"),
    _k("karate-gyaku-tsuki", "Gyaku tsuki",
       "Reverse punch driven by hip rotation.",
       "Ters yumruk: ön bacak sabit, arka kalça döner.", kind="teknik"),
    _k("karate-uraken-uchi", "Uraken uchi",
       "Backfist snap from the elbow.",
       "Ters yumruk sırtıyla kamçı vuruş; dirsek menteşe gibi.", kind="teknik"),
    _k("karate-shuto-uchi", "Shuto uchi",
       "Knife-hand strike.",
       "El kılıcıyla vuruş (boyun hedefli).",
       kind="teknik"),
    _k("karate-empi", "Empi (hiji ate)",
       "Elbow strikes in four directions.",
       "Dirsek darbeleri: öne (mae), yukarı (tate), yana (yoko), geriye (ushiro). "
       "Yakın mesafenin kralı.", kind="teknik"),
    # Teknik — uke
    _k("karate-age-uke", "Age uke",
       "Rising block at 45° above the forehead.",
       "Yukarı blok: ön kol alnın bir yumruk üstünde, 45° açıyla.", kind="teknik"),
    _k("karate-soto-uke", "Soto uke",
       "Outside-inward block.",
       "Dıştan içe blok: yumruk kulak hizasından merkeze.", kind="teknik"),
    _k("karate-uchi-uke", "Uchi uke",
       "Inside-outward block.",
       "İçten dışa blok: kol göğüs önünden dışarı açılır.", kind="teknik"),
    _k("karate-gedan-barai", "Gedan barai",
       "Downward sweep — the most repeated block in kata.",
       "Aşağı süpürme: yumruk karşı omuzdan diz üstüne. Her katanın ilk hareketi.",
       kind="teknik"),
    _k("karate-shuto-uke", "Shuto uke",
       "Knife-hand block in back stance.",
       "El kılıcıyla blok, kokutsu dachi ile birlikte.", kind="teknik"),
    # Teknik — geri
    _k("karate-mae-geri", "Mae geri",
       "Front kick with the ball of the foot; retract faster than you kick.",
       "Öne tekme: diz göğse, ayak topu (koshi) ile it, hızla geri çek.", kind="teknik"),
    _k("karate-mawashi-geri", "Mawashi geri",
       "Roundhouse — knee points, hip turns.",
       "Dairesel tekme: diz hedefi gösterir, kalça döner, ayak sırtıyla temas.",
       kind="teknik"),
    _k("karate-yoko-geri", "Yoko geri",
       "Side kick, thrusting and snapping versions.",
       "Yan tekme: itişli (kekomi) ve kamçılı (keage) iki türü var.", kind="teknik"),
    _k("karate-ushiro-geri", "Ushiro geri",
       "Back kick with the heel, looking over the shoulder.",
       "Geri tekme: topukla, omuz üzerinden bakarak.", kind="teknik"),
    _k("karate-kakato-geri", "Kakato geri",
       "Axe kick — the leg swings up then drops with the heel; used to break a "
       "rising guard.",
       "Balta tekmesi: bacak yukarı savrulup topukla düşer; yükselen korumayı kırmak "
       "için kullanılır.", kind="teknik"),
    _k("karate-nukite", "Nukite",
       "Spear-hand thrust with the fingertips; conditioning comes before power.",
       "Parmak uçlarıyla saplama vuruş (mızrak el). Güçten önce parmak "
       "kondisyonu gelir — makiwara veya kum ile kademeli sertleştir.", kind="teknik"),
]

# --- Taekwondo (WT): Taegeuk + kara kuşak poomsae (kata) + chagi/jireugi/makki/seogi (teknik) ---
TKD_TAEGEUK = [
    ("il", 1, "Keon", "heaven", "gök"),
    ("i", 2, "Tae", "lake", "göl"),
    ("sam", 3, "Ri", "fire", "ateş"),
    ("sa", 4, "Jin", "thunder", "gök gürültüsü"),
    ("o", 5, "Seon", "wind", "rüzgâr"),
    ("yuk", 6, "Gam", "water", "su"),
    ("chil", 7, "Gan", "mountain", "dağ"),
    ("pal", 8, "Gon", "earth", "yer"),
]
TAEKWONDO = [
    _k(f"tkd-taegeuk-{num}", f"Taegeuk {name.capitalize()} Jang",
       f"Taegeuk poomsae {num} — represents {trigram} ({en_sym}).",
       f"Taegeuk poomsae {num} — {trigram} ({tr_sym}) öğesini temsil eder.",
       num == 1)
    for name, num, trigram, en_sym, tr_sym in TKD_TAEGEUK
] + [
    _k("tkd-koryo", "Koryo",
       "First black-belt poomsae — named after the Goryeo dynasty.",
       "İlk siyah kuşak poomsae'si — adını Goryeo hanedanından alır."),
    _k("tkd-keumgang", "Keumgang",
       "'Diamond' — slow, powerful black-belt poomsae.",
       "'Elmas' — yavaş ve güçlü siyah kuşak poomsae'si."),
    _k("tkd-taebaek", "Taebaek",
       "Third black-belt poomsae — named after Mt. Taebaek, symbol of the founding legend.",
       "3. siyah kuşak poomsae'si — kuruluş efsanesinin simgesi Taebaek Dağı'ndan adını alır."),
    _k("tkd-pyongwon", "Pyongwon",
       "'Vast plain' — wide, expansive movements.",
       "'Uçsuz ova' — geniş ve yayılan hareketler."),
    _k("tkd-sipjin", "Sipjin",
       "'Ten' — symbolises steady growth and development.",
       "'On' — istikrarlı büyüme ve gelişimi simgeler."),
    _k("tkd-jitae", "Jitae",
       "'On the earth' — grounded stances, humility toward the ground.",
       "'Yeryüzünde' — yere basan duruşlar, toprağa karşı alçakgönüllülük."),
    _k("tkd-cheonkwon", "Cheonkwon",
       "'Sky' — reverent, expansive movement toward the heavens.",
       "'Gökyüzü' — göğe doğru saygılı ve geniş hareket."),
    _k("tkd-hansu", "Hansu",
       "'Water' — flowing, adaptable movement.",
       "'Su' — akışkan ve uyum sağlayan hareket."),
    _k("tkd-ilyeo", "Ilyeo",
       "'Oneness' — final black-belt poomsae; body and mind as one, named for a monk's teaching.",
       "'Birlik' — son siyah kuşak poomsae'si; beden ve zihnin birliği, bir keşiş öğretisinden adını alır."),
] + [
    # Teknik — chagi
    _k("tkd-ap-chagi", "Ap chagi",
       "Front kick — the mother of all kicks.",
       "Öne tekme: diz göğse, ayak topuyla it. Tüm tekmelerin anasıdır.", True, "teknik"),
    _k("tkd-dollyo-chagi", "Dollyo chagi",
       "Roundhouse — taekwondo's signature.",
       "Dairesel tekme: destek ayağı 90-180° döner, kalça devrilir, ayak sırtıyla vur.",
       kind="teknik"),
    _k("tkd-yop-chagi", "Yop chagi",
       "Side kick with the foot blade.",
       "Yan tekme: diz göğse çekilir, ayak kılıcıyla itiş.", kind="teknik"),
    _k("tkd-dwit-chagi", "Dwit chagi",
       "Back kick — straight line, look first.",
       "Geri tekme: topukla, düz hat üzerinde. Dönüşü kısa tut, bakış önce.",
       kind="teknik"),
    _k("tkd-naeryo-chagi", "Naeryo chagi",
       "Axe kick — requires hamstring flexibility.",
       "Baltalama: bacak yukarı savrulur, topuk düşer. Hamstring esnekliği ister.",
       kind="teknik"),
    _k("tkd-ap-hurigi", "Ap hurigi / Bandal",
       "Whip and crescent kicks of modern competition.",
       "Kamçı ve yarım ay tekmeleri: modern müsabakanın hızlı skorları.", kind="teknik"),
    # Teknik — el
    _k("tkd-momtong-jireugi", "Momtong jireugi",
       "Middle punch — the most frequent poomsae technique.",
       "Gövdeye düz yumruk; karşı el kalçaya çekilir.", kind="teknik"),
    _k("tkd-sonnal-chigi", "Sonnal chigi",
       "Knife-hand strikes, inward and outward.",
       "El kılıcıyla vuruş: içe ve dışa.", kind="teknik"),
    _k("tkd-palkup-chigi", "Palkup chigi",
       "Elbow strike (from Taegeuk 5).",
       "Dirsek darbesi; Taegeuk 5'te tanışırsın.", kind="teknik"),
    # Teknik — makki
    _k("tkd-arae-makki", "Arae makki",
       "Low block.", "Aşağı blok: kol karşı omuzdan diz üstüne süpürür.", kind="teknik"),
    _k("tkd-momtong-makki", "Momtong makki",
       "Middle block, inward and outward.",
       "Gövde bloğu: içe (an) ve dışa (bakat) iki yönü de çalış.", kind="teknik"),
    _k("tkd-olgul-makki", "Olgul makki",
       "High block.", "Yüz bloğu: ön kol alnın üstünde 45°.", kind="teknik"),
    _k("tkd-sonnal-makki", "Sonnal makki",
       "Double knife-hand block in back stance.",
       "El kılıcıyla çift blok, dwit kubi ile birlikte.", kind="teknik"),
    # Teknik — seogi
    _k("tkd-ap-seogi", "Ap seogi",
       "Walking stance.", "Yürüyüş duruşu: doğal adım genişliği.", kind="teknik"),
    _k("tkd-ap-kubi", "Ap kubi",
       "Long front stance.", "Uzun ön duruş: karatedeki zenkutsu'nun karşılığı.",
       kind="teknik"),
    _k("tkd-dwit-kubi", "Dwit kubi",
       "Back stance, 70% rear.", "Geri duruş: ağırlık %70 arkada, ayaklar L.",
       kind="teknik"),
    _k("tkd-juchum-seogi", "Juchum seogi",
       "Horse stance.", "Binici duruş: Taegeuk 7 ve Keumgang'ın temeli.",
       kind="teknik"),
]

CATALOG: dict[str, list[dict]] = {
    "aikijo": AIKIJO,
    "bokken": BOKKEN,
    "jodo": JODO,
    "kenjutsu": KENJUTSU,
    "kendo": KENDO,
    "iaido": IAIDO,
    "aikido": AIKIDO,
    "karate": KARATE,
    "taekwondo": TAEKWONDO,
}

# Hafta temaları: (EN tema, TR tema, o haftanın odak suburi listesi)
# Sıra, (day_num - 1) % len ile her haftanın ilk günü resmi sıradaki ilk suburi
# olacak şekilde döndürülmüştür (Saito/Iwama 20 jo suburi numaralandırması).
WEEKS = [
    ("Tsuki fundamentals", "Tsuki temelleri",
     ["choku tsuki", "kaeshi tsuki", "ushiro tsuki"]),
    ("Uchikomi — striking week", "Uchikomi — vuruş haftası",
     ["men uchi gedan gaeshi", "shomen uchikomi", "renzoku uchikomi"]),
    ("Katate & hasso gaeshi", "Katate & hasso gaeshi",
     ["hasso gaeshi uchi", "hasso gaeshi tsuki", "katate gedan gaeshi"]),
    ("Nagare gaeshi — flowing forms", "Nagare gaeshi — akış formları",
     ["migi nagare gaeshi tsuki", "hidari nagare gaeshi uchi"]),
]


def _build_program_days() -> list[dict]:
    days = []
    for day_num in range(1, 31):
        week_idx = min((day_num - 1) // 7, 3)
        theme_en, theme_tr, focuses = WEEKS[week_idx]
        focus = focuses[(day_num - 1) % len(focuses)]
        if day_num % 7 == 0:
            title_en, title_tr = "Review & light flow", "Tekrar & hafif akış"
            content_en = (
                f"Week theme: {theme_en}. Today is a review day. Warm up 5 minutes "
                "(wrists, shoulders, hips). Then 10 minutes of slow, deliberate repetition "
                "of everything from this week. Half speed, full attention. "
                "Finish with 5 minutes of free movement."
            )
            content_tr = (
                f"Hafta teması: {theme_tr}. Bugün tekrar günü. 5 dakika ısın "
                "(bilek, omuz, kalça). Sonra bu haftanın tüm çalışmasını 10 dakika yavaş "
                "ve bilinçli tekrar et. Yarı hız, tam dikkat. "
                "5 dakika serbest hareketle bitir."
            )
        else:
            title_en = f"Focus: {focus}"
            title_tr = f"Odak: {focus}"
            content_en = (
                f"Week theme: {theme_en}. Warm up 5 minutes (wrists, shoulders, hips). "
                f"Main work: {focus} — 3 sets of 20 repetitions, rest between sets. "
                "Last set slower than the first: precision over speed. "
                "If you haven't learned this movement from a teacher yet, ask yours first. "
                "Log your session when you're done."
            )
            content_tr = (
                f"Hafta teması: {theme_tr}. 5 dakika ısın (bilek, omuz, kalça). "
                f"Ana çalışma: {focus} — 3 set x 20 tekrar, setler arası dinlen. "
                "Son set ilkinden yavaş: hızdan önce isabet. "
                "Bu hareketi henüz hocandan öğrenmediysen önce ona danış. "
                "Bitirince seansını kaydet."
            )
        days.append({
            "day_number": day_num,
            "title_en": title_en,
            "title_tr": title_tr,
            "content_en": content_en,
            "content_tr": content_tr,
        })
    return days


# --- Bokken 30 gün programı (B-41a): metin YALNIZ docs/team/content/verified/2026-11-15-30-gun-bokken-programi.md ---
BOKKEN_PROGRAM_SLUG = "30-day-bokken-suburi"

BOKKEN_WEEKS = [
    ("Foundation — ichi no suburi", "Temel — ichi no suburi"),  # gün 1-7
    ("Stepping back — ni & san no suburi", "Geri adım — ni ve san no suburi"),  # gün 8-14
    ("Advancing cuts — yon & go no suburi", "İlerleyen kesişler — yon ve go no suburi"),  # gün 15-21
    ("Cut and thrust — roku & shichi no suburi", "Kesiş ve tsuki — roku ve shichi no suburi"),  # gün 22-28
]
BOKKEN_JOINING = ("Joining: full series", "Birleştirme: tüm seri")  # gün 29-30

# (odak TR, focus EN); 7/14/21/28 tekrar günü
BOKKEN_DAY_FOCUS = [
    ("Duruş (migi hanmi) + ichi no suburi, yavaş", "Stance (migi hanmi) + ichi no suburi, slow"),
    ("Ichi no suburi: 3 set x 10+", "Ichi no suburi: 3 sets of 10+"),
    ("Ichi no suburi: kesiş ve ayak uyumu", "Ichi no suburi: cut and foot together"),
    ("Ichi no suburi: hanmi duruşu, kesişte merkez hattı", "Ichi no suburi: hanmi stance, cutting on the centre line"),
    ("Ichi no suburi: ayna karşısında, kılıç hattı", "Ichi no suburi: in front of a mirror, sword line"),
    ("Ichi no suburi: uzun set, son set en yavaş", "Ichi no suburi: long set, last set slowest"),
    ("Tekrar günü (hafta 1)", "Review day (week 1)"),
    ("Ichi no suburi ısınma, sonra ni no suburi tanışma", "Ichi warm-up, then meet ni no suburi"),
    ("Ni no suburi: geri adım ve kılıcı kaldırma", "Ni no suburi: step back and raise"),
    ("Ichi + ni no suburi, dönüşümlü", "Ichi + ni no suburi, alternating"),
    ("Ichi ısınma, sonra san no suburi tanışma", "Ichi warm-up, then meet san no suburi"),
    ("San no suburi: geri adımla aşağı indirme, sonra kesiş", "San no suburi: step back and lower, then cut"),
    ("Ni + san no suburi, dönüşümlü", "Ni + san no suburi, alternating"),
    ("Tekrar günü (hafta 2: ichi, ni, san)", "Review day (week 2: ichi, ni, san)"),
    ("Ichi-ni-san ısınma, sonra yon no suburi tanışma", "1-3 warm-up, then meet yon no suburi"),
    ("Yon no suburi: ardışık kesişler, sağ-sol", "Yon no suburi: continuous cuts, right-left"),
    ("Go no suburi tanışma (hocana danış)", "Meet go no suburi (ask your teacher)"),
    ("Go no suburi: sağ-sol yönde çapraz kesiş", "Go no suburi: diagonal cuts, both sides"),
    ("Yon + go no suburi, dönüşümlü", "Yon + go no suburi, alternating"),
    ("Ichi'den yon'a kadar yavaş geçiş", "Slow run from ichi to yon"),
    ("Tekrar günü (hafta 3: yon, go)", "Review day (week 3: yon, go)"),
    ("Yon-go ısınma, sonra roku no suburi tanışma", "Yon-go warm-up, then meet roku no suburi"),
    ("Roku no suburi: kesişten tsuki'ye geçiş", "Roku no suburi: from cut to thrust"),
    ("Shichi no suburi tanışma", "Meet shichi (nana) no suburi"),
    ("Shichi no suburi: kesiş, adım, tsuki", "Shichi no suburi: cut, step, thrust"),
    ("Roku + shichi no suburi, dönüşümlü", "Roku + shichi no suburi, alternating"),
    ("Ichi'den shichi'ye tüm seri, yarı hız", "Full series 1-7 at half speed"),
    ("Tekrar günü (hafta 4: roku, shichi)", "Review day (week 4: roku, shichi)"),
    ("Tüm seri, ayna karşısında; en zayıf suburi'ye ekstra tur",
     "Full series in front of a mirror; extra round on the weakest"),
    ("Tüm seri, sakin tempoda; ilerlemeni kaydet", "Full series, calm tempo; log your progress"),
]


def _build_bokken_program_days() -> list[dict]:
    days = []
    for day_num in range(1, 31):
        theme_en, theme_tr = BOKKEN_WEEKS[(day_num - 1) // 7] if day_num <= 28 else BOKKEN_JOINING
        focus_tr, focus_en = BOKKEN_DAY_FOCUS[day_num - 1]
        if day_num % 7 == 0:
            title_en, title_tr = focus_en, focus_tr
            content_tr = (
                f"Hafta teması: {theme_tr}. Bugün tekrar günü. 5 dakika ısın (bilek, omuz, kalça). "
                "Sonra bu haftanın suburi'lerini 10 dakika yavaş ve bilinçli tekrar et. "
                "Yarı hız, tam dikkat. 5 dakika serbest hareketle bitir."
            )
            content_en = (
                f"Week theme: {theme_en}. Review day. Warm up 5 minutes (wrists, shoulders, hips). "
                "Then 10 minutes of slow, deliberate repetition of this week's suburi. "
                "Half speed, full attention. Finish with 5 minutes of free movement."
            )
        else:
            title_en, title_tr = f"Focus: {focus_en}", f"Odak: {focus_tr}"
            content_tr = (
                f"Hafta teması: {theme_tr}. 5 dakika ısın (bilek, omuz, kalça). "
                f"Ana çalışma: {focus_tr}. Her suburi için en az 10 tekrar önerilir; "
                "ihtiyacın kadar set yap, son set ilkinden yavaş olsun: hızdan önce isabet. "
                "Bu hareketi henüz hocandan öğrenmediysen önce ona danış. Bitirince seansını kaydet."
            )
            content_en = (
                f"Week theme: {theme_en}. Warm up 5 minutes (wrists, shoulders, hips). "
                f"Main work: {focus_en}. At least 10 repetitions per suburi is suggested; "
                "do as many sets as you need, last set slower than the first: precision over speed. "
                "If you haven't learned this movement from a teacher yet, ask yours first. Log your session when done."
            )
        days.append({
            "day_number": day_num, "title_en": title_en, "title_tr": title_tr,
            "content_en": content_en, "content_tr": content_tr,
        })
    return days


# --- Karate 30 gün programı (B-41b): metin YALNIZ docs/team/content/verified/2026-11-25-30-gun-karate-programi.md ---
KARATE_PROGRAM_SLUG = "30-day-karate-kihon"

KARATE_WEEKS = [
    ("Stances and first strikes", "Duruşlar ve ilk teknikler"),  # gün 1-7
    ("Stepping and reverse punch", "Adımlı ve ters yumruk"),  # gün 8-14
    ("Blocks and front kick", "Bloklar ve mae geri"),  # gün 15-21
    ("First kata — Taikyoku Shodan", "İlk kata — Taikyoku Shodan"),  # gün 22-28
]
KARATE_JOINING = ("Joining: kihon and kata", "Birleştirme: kihon ve kata")  # gün 29-30

# (odak TR, focus EN); 7/14/21/28 tekrar günü
KARATE_DAY_FOCUS = [
    ("Zenkutsu dachi: duruşu kur, yavaş ağırlık aktarımı", "Zenkutsu dachi: set the stance, slow weight shift"),
    ("Gedan barai: zenkutsu dachi'de, sağ-sol", "Gedan barai in zenkutsu dachi, both sides"),
    ("Choku tsuki: yumruk ve hikite (karşı el kalçaya)", "Choku tsuki: fist and hikite"),
    ("Choku tsuki + gedan barai, dönüşümlü", "Choku tsuki + gedan barai, alternating"),
    ("Kiba dachi tanışma: duruşu zorlamadan kur, kısa süre sabit dur",
     "Meet kiba dachi: set it without forcing, short holds"),
    ("Kiba dachi'de choku tsuki; zenkutsu ile dönüşümlü",
     "Choku tsuki in kiba dachi; alternate with zenkutsu"),
    ("Tekrar günü (hafta 1)", "Review day (week 1)"),
    ("Zenkutsu ısınma, sonra oi tsuki tanışma", "Warm-up, then meet oi tsuki"),
    ("Oi tsuki: adım ve yumruk aynı anda bitsin (kime)", "Oi tsuki: foot and fist finish together (kime)"),
    ("Oi tsuki + gedan barai, ileri-geri hat", "Oi tsuki + gedan barai along a line"),
    ("Gyaku tsuki tanışma: duruş yerinde, kalça tam döner, arka bacak iter",
     "Meet gyaku tsuki: stance stays, hips turn fully, back leg drives"),
    ("Gyaku tsuki: hikite ile birlikte, yavaştan hıza", "Gyaku tsuki with hikite, slow to fast"),
    ("Oi tsuki + gyaku tsuki, dönüşümlü", "Oi tsuki + gyaku tsuki, alternating"),
    ("Tekrar günü (hafta 2)", "Review day (week 2)"),
    ("Yumruk ısınma, sonra age uke tanışma", "Punch warm-up, then meet age uke"),
    ("Age uke: kol yolu, sağ-sol", "Age uke: arm path, both sides"),
    ("Soto uke tanışma", "Meet soto uke"),
    ("Uchi uke tanışma", "Meet uchi uke"),
    ("Gedan barai + üç blok, ardından yumruk", "Gedan barai + three blocks, then a punch"),
    ("Mae geri tanışma: diz göğse, ayak topu, hızla geri çek",
     "Meet mae geri: knee up, ball of foot, pull back quickly"),
    ("Tekrar günü (hafta 3: bloklar, mae geri)", "Review day (week 3: blocks, mae geri)"),
    ("Kihon ısınma (yumruk, blok, mae geri), sonra Taikyoku Shodan tanışma: yalnız gedan barai ve oi tsuki'den kurulu",
     "Kihon warm-up, then meet Taikyoku Shodan: built only from gedan barai and oi tsuki"),
    ("Taikyoku Shodan: H (I) şeklindeki zemin deseni (embusen), yürüyerek, teknik yapmadan",
     "Taikyoku Shodan: walk the H (I) shaped embusen without techniques"),
    ("Taikyoku Shodan: ilk bölüm (1-8. hareketler, ilk kiai'ye kadar), sayarak",
     "Taikyoku Shodan: first section (moves 1-8, up to the first kiai), counting"),
    ("Taikyoku Shodan: ikinci bölüm (9-20. hareketler, 270° dönüşten sona), sayarak",
     "Taikyoku Shodan: second section (moves 9-20, from the 270° turn to the end), counting"),
    ("Taikyoku Shodan: baştan sona, yavaş, sayarak", "Taikyoku Shodan: full, slow, counting"),
    ("Taikyoku Shodan: akışla; sayma bırakılabilir", "Taikyoku Shodan: flowing; counting optional"),
    ("Tekrar günü (hafta 4: Taikyoku Shodan)", "Review day (week 4)"),
    ("Kihon tam sıra (duruş, yumruk, blok, mae geri) + Taikyoku Shodan",
     "Full kihon run + Taikyoku Shodan"),
    ("Kihon + Taikyoku Shodan, sakin tempoda; ilerlemeni kaydet",
     "Kihon + Taikyoku Shodan, calm tempo; log your progress"),
]


def _build_karate_program_days() -> list[dict]:
    days = []
    for day_num in range(1, 31):
        theme_en, theme_tr = KARATE_WEEKS[(day_num - 1) // 7] if day_num <= 28 else KARATE_JOINING
        focus_tr, focus_en = KARATE_DAY_FOCUS[day_num - 1]
        if day_num % 7 == 0:
            title_en, title_tr = focus_en, focus_tr
            content_tr = (
                f"Hafta teması: {theme_tr}. Bugün tekrar günü. 5 dakika ısın (bilek, omuz, kalça, diz). "
                "Sonra bu haftanın tekniklerini 10 dakika yavaş ve bilinçli tekrar et. "
                "Yarı hız, tam dikkat. 5 dakika serbest hareketle bitir. "
                "Duruşları zorlama; rahatsızlık hissedersen dur ve hocana danış."
            )
            content_en = (
                f"Week theme: {theme_en}. Review day. Warm up 5 minutes (wrists, shoulders, hips, knees). "
                "Then 10 minutes of slow, deliberate repetition of this week's techniques. "
                "Half speed, full attention. Finish with 5 minutes of free movement. "
                "Don't force the stances; if something feels wrong, stop and ask your teacher."
            )
        else:
            title_en, title_tr = f"Focus: {focus_en}", f"Odak: {focus_tr}"
            if day_num in (24, 25):
                reps_tr, reps_en = "bölümü baştan sona en az 10 kez", "the section start to finish at least 10 times"
            elif day_num in (26, 27):
                reps_tr, reps_en = "katayı baştan sona en az 10 kez", "the kata start to finish at least 10 times"
            else:
                reps_tr, reps_en = "her hareket için en az 10 tekrar", "at least 10 reps per movement"
            content_tr = (
                f"Hafta teması: {theme_tr}. 5 dakika ısın (bilek, omuz, kalça, diz). "
                f"Ana çalışma: {focus_tr}. Öneri: {reps_tr}; "
                "ihtiyacın kadar set yap, son set ilkinden yavaş olsun: hızdan önce doğru form. "
                "Duruşları zorlama; rahatsızlık hissedersen dur ve hocana danış. "
                "Yanında hocan varsa onun çizgisi önceliklidir; hocan yoksa buradan, temelden başla. "
                "Bitirince seansını kaydet."
            )
            content_en = (
                f"Week theme: {theme_en}. Warm up 5 minutes (wrists, shoulders, hips, knees). "
                f"Main work: {focus_en}. Suggested: {reps_en}; "
                "do as many sets as you need, last set slower than the first: correct form before speed. "
                "Don't force the stances; if something feels wrong, stop and ask your teacher. "
                "If you have a teacher, follow their line; if not, start here, from the basics. "
                "Log your session when done."
            )
        days.append({
            "day_number": day_num, "title_en": title_en, "title_tr": title_tr,
            "content_en": content_en, "content_tr": content_tr,
        })
    return days


# --- Taekwondo 30 gün programı (B-41c): metin YALNIZ docs/team/content/verified/2026-11-30-30-gun-taekwondo-programi.md ---
TAEKWONDO_PROGRAM_SLUG = "30-day-taekwondo-kibon"

TKD_WEEKS = [
    ("Stances and first techniques", "Duruşlar ve ilk teknikler"),  # gün 1-7
    ("Blocks and punch combinations", "Bloklar ve yumruk birleşimleri"),  # gün 8-14
    ("Front kick (ap chagi)", "Öne tekme (ap chagi)"),  # gün 15-21
    ("First poomsae — Taegeuk 1", "İlk poomsae — Taegeuk 1"),  # gün 22-28
]
TKD_JOINING = ("Joining: basics and poomsae", "Birleştirme: temel ve poomsae")  # gün 29-30

# (odak TR, focus EN); 7/14/21/28 tekrar günü
TKD_DAY_FOCUS = [
    ("Hazır duruşu (naranhi seogi, kibon junbi) ve ap seogi (yürüyüş duruşu): duruşu kur, yavaş ağırlık aktarımı",
     "Ready posture (naranhi seogi, kibon junbi) and ap seogi (walking stance): set it, slow weight shift"),
    ("Ap seogi'de adım adım yürü, sağ-sol; bakış ve duruş yüksekliği sabit",
     "Walk in ap seogi, both sides; steady gaze and height"),
    ("Ap gubi (ön duruş) tanışma: duruşu zorlamadan kur",
     "Meet ap gubi (front stance): set it without forcing"),
    ("Ap seogi ve ap gubi arasında geçiş",
     "Transition between ap seogi and ap gubi"),
    ("Momtong jireugi (gövdeye yumruk): yumruk yolu, yavaş",
     "Momtong jireugi (middle punch): the punch path, slowly"),
    ("Momtong jireugi ap seogi'de ve ap gubi'de, sağ-sol, yavaş ve kontrollü",
     "Momtong jireugi in ap seogi and ap gubi, both sides, slow and controlled"),
    ("Tekrar günü (hafta 1)",
     "Review day (week 1)"),
    ("Duruş ısınma, sonra arae makki (aşağı blok) tanışma",
     "Stance warm-up, then meet arae makki (low block)"),
    ("Arae makki: kol yolu, sağ-sol",
     "Arae makki: arm path, both sides"),
    ("Arae makki + momtong jireugi, dönüşümlü",
     "Arae makki + momtong jireugi, alternating"),
    ("Momtong an makki (içe gövde bloğu): tanışma ve kol yolu, sağ-sol",
     "Momtong an makki (inward middle block): meet it, arm path, both sides"),
    ("Eolgul makki (yukarı blok): tanışma ve kol yolu, sağ-sol",
     "Eolgul makki (high block): meet it, arm path, both sides"),
    ("Arae makki, momtong an makki, eolgul makki; her bloktan sonra momtong jireugi, bir hat boyunca",
     "Low, inward middle and high block, each followed by a punch, along a line"),
    ("Tekrar günü (hafta 2)",
     "Review day (week 2)"),
    ("Ap chagi için hazırlık: hafif dinamik esneme, denge, diz çekme",
     "Prep for ap chagi: light dynamic stretching, balance, knee lift"),
    ("Ap chagi tanışma: yavaş, alçak hedefle; diz yukarı, ayak topuyla it",
     "Meet ap chagi: slow, low target; knee up, push with the ball of the foot"),
    ("Ap chagi: iki bacak, geri çekiş ve ayağı yere kontrolle koyma",
     "Ap chagi, both legs: retract and place the foot with control"),
    ("Ap chagi: duran destek ayağında denge ve duruş yüksekliği",
     "Ap chagi: supporting-leg balance and steady height"),
    ("Ap chagi + momtong jireugi, dönüşümlü",
     "Ap chagi + momtong jireugi, alternating"),
    ("Blok + ap chagi + yumruk, kısa bir hat boyunca",
     "Block + ap chagi + punch along a short line"),
    ("Tekrar günü (hafta 3: bloklar, ap chagi)",
     "Review day (week 3: blocks, ap chagi)"),
    ("Temel ısınma (duruş, blok, yumruk, ap chagi), sonra Taegeuk 1 tanışma: bu ay çalışılan tekniklerden kurulu",
     "Basics warm-up, then meet Taegeuk 1: built from this month's techniques"),
    ("Taegeuk 1: zemin deseni (hat yapısı), yürüyerek, teknik yapmadan",
     "Taegeuk 1: walk the floor pattern without techniques"),
    ("Taegeuk 1: ilk bölüm, sayarak (bölüm sınırı kata sayfasındaki dökümden)",
     "Taegeuk 1: first section, counting (boundary per the kata page)"),
    ("Taegeuk 1: ikinci bölüm, sayarak",
     "Taegeuk 1: second section, counting"),
    ("Taegeuk 1: baştan sona, yavaş, sayarak",
     "Taegeuk 1: full, slow, counting"),
    ("Taegeuk 1: akışla; sayma bırakılabilir",
     "Taegeuk 1: flowing; counting optional"),
    ("Tekrar günü (hafta 4: Taegeuk 1)",
     "Review day (week 4)"),
    ("Temel tam sıra (duruş, blok, yumruk, ap chagi) + Taegeuk 1",
     "Full basics run + Taegeuk 1"),
    ("Temel + Taegeuk 1, sakin tempoda; ilerlemeni kaydet",
     "Basics + Taegeuk 1, calm tempo; log your progress"),
]


def _build_taekwondo_program_days() -> list[dict]:
    days = []
    for day_num in range(1, 31):
        theme_en, theme_tr = TKD_WEEKS[(day_num - 1) // 7] if day_num <= 28 else TKD_JOINING
        focus_tr, focus_en = TKD_DAY_FOCUS[day_num - 1]
        if day_num % 7 == 0:
            title_en, title_tr = focus_en, focus_tr
            content_tr = (
                f"Hafta teması: {theme_tr}. Bugün tekrar günü. 5 dakika ısın (bilek, omuz, kalça, diz, ayak bileği). "
                "Sonra bu haftanın tekniklerini 10 dakika yavaş ve bilinçli tekrar et. "
                "Yarı hız, tam dikkat. 5 dakika serbest hareketle bitir. "
                "Duruşları ve tekmeleri zorlama; rahatsızlık hissedersen dur ve hocana danış."
            )
            content_en = (
                f"Week theme: {theme_en}. Review day. Warm up 5 minutes (wrists, shoulders, hips, knees, ankles). "
                "Then 10 minutes of slow, deliberate repetition of this week's techniques. "
                "Half speed, full attention. Finish with 5 minutes of free movement. "
                "Don't force the stances or kicks; if something feels wrong, stop and ask your teacher."
            )
        else:
            title_en, title_tr = f"Focus: {focus_en}", f"Odak: {focus_tr}"
            if day_num in (24, 25):
                reps_tr = "Öneri: bölümü baştan sona en az 10 kez; "
                reps_en = "Suggested: the section start to finish at least 10 times; "
            elif day_num in (26, 27):
                reps_tr = "Öneri: poomsae'yi baştan sona en az 10 kez; "
                reps_en = "Suggested: the poomsae start to finish at least 10 times; "
            else:
                reps_tr = "Her hareket için en az 10 tekrar önerilir (tekmelerde her bacak için); "
                reps_en = "At least 10 reps per movement (per leg for kicks) is a suggestion; "
            content_tr = (
                f"Hafta teması: {theme_tr}. 5 dakika ısın (bilek, omuz, kalça, diz, ayak bileği). "
                f"Ana çalışma: {focus_tr}. {reps_tr}"
                "ihtiyacın kadar set yap, son set ilkinden yavaş olsun: hızdan önce doğru form. "
                "Duruşları ve tekmeleri zorlama; rahatsızlık hissedersen dur ve hocana danış. "
                "Yanında hocan varsa onun çizgisi önceliklidir; hocan yoksa buradan, temelden başla. "
                "Bitirince seansını kaydet."
            )
            content_en = (
                f"Week theme: {theme_en}. Warm up 5 minutes (wrists, shoulders, hips, knees, ankles). "
                f"Main work: {focus_en}. {reps_en}"
                "do as many sets as you need, last set slower than the first: correct form before speed. "
                "Don't force the stances or kicks; if something feels wrong, stop and ask your teacher. "
                "If you have a teacher, follow their line; if not, start here, from the basics. "
                "Log your session when done."
            )
        days.append({
            "day_number": day_num, "title_en": title_en, "title_tr": title_tr,
            "content_en": content_en, "content_tr": content_tr,
        })
    return days


async def _seed_program(db, slug: str, fields: dict, days: list[dict]) -> None:
    """Program yalnız slug'ı yokken eklenir (idempotent); var olan programa/ilerlemeye dokunulmaz."""
    exists = (await db.execute(select(Program.id).where(Program.slug == slug))).scalar_one_or_none()
    if exists is not None:
        return
    program = Program(slug=slug, duration_days=30, **fields)
    db.add(program)
    await db.flush()
    for day in days:
        db.add(ProgramDay(program_id=program.id, **day))


async def seed_content() -> None:
    async with async_session() as db:
        all_slugs: set[str] = set()
        for discipline, items in CATALOG.items():
            for i, item in enumerate(items):
                values = {**item, "discipline": discipline, "sort_order": i}
                all_slugs.add(item["slug"])
                stmt = pg_insert(Kata).values(**values).on_conflict_do_update(
                    index_elements=["slug"],
                    set_={k: v for k, v in values.items() if k != "slug"},
                )
                await db.execute(stmt)

        # Aiki-jo videoları yalnız video_url boşsa yazılır: admin'den girilen değer hep önceliklidir
        for slug, video_id in AIKIJO_VIDEOS.items():
            await db.execute(
                Kata.__table__.update()
                .where(Kata.slug == slug, Kata.video_url.is_(None))
                .values(video_url=f"https://www.youtube.com/embed/{video_id}")
            )

        # Katalogdan çıkarılan/yeniden adlandırılan eski satırları temizle
        # (kata tablosuna FK yok — pratik kayıtları etkilenmez).
        await db.execute(Kata.__table__.delete().where(Kata.slug.not_in(all_slugs)))

        await _seed_program(
            db,
            "30-day-jo-suburi",
            dict(
                title_en="30-Day Jo Suburi Program",
                title_tr="30 Günlük Jo Suburi Programı",
                description_en=(
                    "One month of daily, structured jo suburi practice. "
                    "Four weekly themes: thrusts, strikes, one-handed and hasso forms, "
                    "and flowing forms. About 10–20 minutes a day."
                ),
                description_tr=(
                    "Bir ay boyunca her gün yapılandırılmış jo suburi çalışması. "
                    "Dört haftalık tema: dürtüşler, vuruşlar, tek el ve hasso formları, "
                    "akış formları. Günde yaklaşık 10–20 dakika."
                ),
            ),
            _build_program_days(),
        )
        await _seed_program(
            db,
            BOKKEN_PROGRAM_SLUG,
            dict(
                title_en="30-Day Bokken Suburi Program",
                title_tr="30 Günlük Bokken Suburi Programı",
                description_tr=(
                    "Bir ay boyunca her gün yapılandırılmış bokken suburi çalışması. "
                    "Önce ichi no suburi, sonra sırayla 2-7. Dört haftalık tema, ardından iki "
                    "birleştirme günü. Günde yaklaşık 10-20 dakika; tekrar sayıları tavsiyedir."
                ),
                description_en=(
                    "One month of daily, structured bokken suburi practice (aiki-ken suburi 1-7). "
                    "Start with ichi no suburi, then add the rest in order. Four weekly themes "
                    "plus two joining days. About 10-20 minutes a day; rep counts are suggestions."
                ),
            ),
            _build_bokken_program_days(),
        )

        await _seed_program(
            db,
            KARATE_PROGRAM_SLUG,
            dict(
                title_en="30-Day Karate Kihon Program",
                title_tr="30 Günlük Karate Kihon Programı",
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
            ),
            _build_karate_program_days(),
        )

        await _seed_program(
            db,
            TAEKWONDO_PROGRAM_SLUG,
            dict(
                title_en="30-Day Taekwondo Beginner Program",
                title_tr="30 Günlük Taekwondo Başlangıç Programı",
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
            ),
            _build_taekwondo_program_days(),
        )

        await db.commit()
