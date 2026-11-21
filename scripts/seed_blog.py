"""Başlangıç blog içeriği: örnek kullanıcılar (girişi olmayan, rastgele
şifreli, gizli profiller; yazılar sitede "Joryu Ekibi" olarak görünür) + branş başına bir yazı. Idempotent — kullanıcı adı
veya yazı başlığı zaten varsa atlar.

Çalıştırma:  docker compose exec app python scripts/seed_blog.py
"""

import asyncio
import secrets

from sqlalchemy import select

from app.constants import DEMO_EMAIL_SUFFIX
from app.db import async_session
from app.models import Post, User
from app.routers.blog import _slugify
from app.security import hash_password

USERS = [
    {"username": "kenshin-yolda", "display_name": "Kenshin", "discipline": "aikijo",
     "bio": "İki yıldır her sabah jo. Bahçede, yağmurda, otel odasında."},
    {"username": "sabah-keiko", "display_name": "Deniz", "discipline": "karate",
     "bio": "Shotokan. Kata'nın tekrar sayısıyla değil, niyetiyle ilgileniyorum."},
    {"username": "tatami-notlari", "display_name": "Tatami Notları", "discipline": "iaido",
     "bio": "Iaido günlüğü. Yavaş olan hızlıdır."},
    {"username": "suburi-defteri", "display_name": "Suburi Defteri", "discipline": "bokken",
     "bio": "Aiki-ken çalışıyorum. Yedi suburi, bin tekrar."},
    {"username": "poomsae-calismasi", "display_name": "Poomsae Çalışması", "discipline": "taekwondo",
     "bio": "Taegeuk'ten siyah kuşak poomsae'lerine giden yolun günlüğü."},
    {"username": "aksam-keiko", "display_name": "Kaan", "discipline": "jodo",
     "bio": "ZNKR Seitei Jodo çalışıyorum. Kılıca karşı sopa — hep kılıç kazanır, ta ki kazanmayana kadar."},
    {"username": "yalniz-kilic", "display_name": "Ege", "discipline": "kenjutsu",
     "bio": "Koryu kenjutsu meraklısı. Kata tek başına da çalışılır, rakip her zaman hayalidir."},
]

POSTS = [
    {
        "username": "kenshin-yolda",
        "title": "Jo Nedir? Dört Şeftali Ağacından Dojoya",
        "discipline": "aikijo",
        "body": """Jo, yaklaşık 128 cm uzunluğunda, düz ve tırtıksız bir Japon sopasıdır. Kılıç kadar karizmatik görünmeyebilir; ama elinize aldığınız anda anlarsınız: iki ucu da yaşayan, menzili sürekli değişen, saklayacak hiçbir şeyi olmayan bir silahtır.

## Kısa tarih

Jo'nun en bilinen hikâyesi 17. yüzyılın başına dayanır. Rivayete göre samuray Muso Gonnosuke, efsanevi kılıç ustası Miyamoto Musashi'ye yenildikten sonra inzivaya çekilir, yeni bir sopa tekniği geliştirir ve Shinto Muso-ryu jojutsu'yu kurar. Okulun kendi aktarımına göre Gonnosuke daha sonra Musashi'yle yeniden karşılaşıp onu yenmiştir; bu ikinci karşılaşma okul dışındaki kaynaklarla doğrulanamaz. Bugün jo iki büyük gelenekte yaşar:

- **Jodo / jojutsu:** kılıca karşı jo — Shinto Muso-ryu ve ZNKR'nin standartlaştırdığı Seitei Jodo
- **Aiki-jo:** aikidonun kurucusu Morihei Ueshiba'nın geliştirdiği, Iwama müfredatıyla (20 suburi, 13'lü ve 31'li kata) yayılan çalışma

## Neden jo ile başlamalı?

Jo ile başlamanın bir gerekçesi şu görüşle özetlenebilir: **jo affedicidir ama yalan söylemez.** Bu bakışa göre kılıçta kesişin doğru olup olmadığı başlangıçta her zaman kolay fark edilmez; jo'da ise dengesiz bir tsuki çoğu zaman sopanın elinizde kımıldamasıyla kendini belli eder.

> Jo, özellikle jododa, vücudun iki yanında da kullanılır: temel teknikler hem sağdan hem soldan çalışılır, eller yer değiştirir. Kılıç çalışmasında bu kadar iki taraflı bir kullanım daha az görülür.

## İlk jo'nuzu seçerken

- **Uzunluk:** geleneksel ölçü yaklaşık 128 cm (4 shaku 2 sun 1 bu). Boyunuza uygun ölçü dojodan dojoya değişebilir; satın almadan önce hocanıza danışın.
- **Ağaç:** Japonya'da beyaz meşe (shiro kashi) standarttır. Türkiye'de dişbudak veya gürgen iyi iş görür; budaksız ve düz olsun.
- **Çap:** 24-26 mm arası. İnce jo hızlıdır ama kumijo'da (eşli çalışma) darbe yer.

Başlamak için dojo bile şart değil: iki metre boşluk, bir jo ve günde on beş dakika. Gerisi tekrar.""",
    },
    {
        "username": "sabah-keiko",
        "title": "Dachi: Karatenin Temeli Ayaklarda Kurulur",
        "discipline": "karate",
        "body": """Yeni başlayanlar yumruğa bakar, ustalar ayaklara. Dachi (duruş), karatede tekniğin taşıyıcı kolonudur: duruş yanlışsa yumruk ne kadar hızlı olursa olsun güç yere kaçar.

## Üç temel dachi

**Zenkutsu dachi (öne eğilimli duruş).** Ön diz bükük, arka bacak gergin, ağırlığın kabaca %60'ı önde. Kontrol: dizinizin üstünden baktığınızda ayak parmaklarınızı görmemelisiniz. Oi tsuki ve gyaku tsuki'nin evi burasıdır — kalça dönüşü bu duruştan güç alır.

**Kokutsu dachi (geriye eğilimli duruş).** Ağırlığın ~%70'i arkada, ayaklar L biçiminde. Savunmanın duruşudur; shuto uke ile birlikte öğrenilir. En sık hata: arka dizin içe çökmesi. Diz, ayak ucuyla aynı yöne bakmalı.

**Kiba dachi (binici duruş).** Ayaklar paralel, iki omuz genişliği, dizler dışa itilmiş, sırt dik. Tekki katalarının tamamı bu duruşta yapılır. İlk hedef: bir dakika kımıldamadan durabilmek. Bacaklarınız titriyorsa doğru yapıyorsunuz demektir.

## Çalışma önerisi

1. Ayna karşısında her duruşta 30'ar saniye — haftada üç gün
2. Duruşlar arası geçiş: zenkutsu → kokutsu → kiba, adım almadan kalça dönüşüyle
3. Ayda bir kez telefonla video çekip ilk ayınızla kıyaslayın

> Duruş çalışması sıkıcıdır. Sıkıcı olduğu için de çoğu kişi atlar; aradaki fark tam olarak burada açılır.

Not: isimler stiller arasında değişebilir (ör. taekwondoda ap kubi, juchum seogi). Prensip aynıdır: kökü sağlam olmayan ağaç rüzgârda eğilir.""",
    },
    {
        "username": "suburi-defteri",
        "title": "Aiki-ken'e Başlarken: Yedi Suburi Neden Bu Kadar Önemli?",
        "discipline": "bokken",
        "body": """Aiki-ken'e yeni başlayanlar genellikle kumitachi (eşli form) çalışmaya can atar — kılıç kılıca karşı gelince heyecan orada. Ama Saito yönteminin temeli yedi suburi'dir; kumitachi'nin her hareketi bu yedisinin bir kombinasyonundan ibarettir.

## Yedi suburi, kısaca

1. **Ikkajo no suburi** — dikey kesiş, shomen'e iniş
2. **Nikajo no suburi** — kesiş + kesiş (iki vuruşluk zincir)
3. **Sankajo no suburi** — üç kesişlik zincir
4. **Shihogiri** — dört yöne kesiş
5. **Gyaku kesa giri** — ters çapraz kesiş
6. **Zengo giri** — öne-arkaya kesiş
7. **Sonkyo giri** — çömelerek kesiş

## Neden tek başına yeterli değil, ama şart

Suburi'yi tek başına bin kez tekrar etseniz bile kumitachi'deki mesafe ve zamanlama hissini vermez — o ancak eşli çalışmada gelir. Ama suburi olmadan kumitachi'ye girerseniz kesişiniz güvenilmez olur: mesafe doğru olsa bile kılıç hattı kayar.

> Suburi, kılıcın "dilini" öğrendiğiniz yerdir. Kumitachi, o dille konuştuğunuz yer.

## Solo çalışma önerisi

- Her suburi'yi günde 10 tekrar, yavaş ve kontrollü — hız sonra gelir
- Aynadan değil, gölgenizden çalışın: kesişin düz olup olmadığını gölge söyler
- Shihogiri'de dönüşler arası duraklamayın; dört kesiş tek nefeste bitmeli

Kılıcınız yoksa endişelenmeyin — düzgün bir sopa veya süpürge sapı bile mesafe ve kalça dönüşünü öğretir. Gerçek kılıcın ağırlığı ancak temel oturunca fark yaratır.""",
    },
    {
        "username": "poomsae-calismasi",
        "title": "Poomsae Çalışırken Gözden Kaçan Üç Detay",
        "discipline": "taekwondo",
        "body": """Taegeuk serisini ezberleyen çoğu kişi hareket sırasını doğru bilir ama üç detayı gözden kaçırır — ve bu üçü, bir poomsae'yi "doğru" ile "iyi" arasında ayıran şeydir.

## 1. Duraklama noktaları (jumbi ve son duruş)

Her poomsae hazır duruşla (jumbi seogi) başlar ve biter; aradaki geçiş çoğu kişide aceleyle olur. Oysa jumbi'de bir nefeslik durmak, hakemin (ya da izleyicinin) gördüğü ilk ve son şeydir. Taegeuk'ün başında ve sonunda tam iki saniye kıpırdamadan durun.

## 2. Nefes ve kihap zamanlaması

Kihap (haykırış), rastgele bir hareketle değil, poomsae'nin "vurgu" noktasıyla eşleşir — genelde en güçlü tekniğin geldiği an. Taegeuk Sam-jang'da örneğin çift yumruk anında gelir. Nefesinizi o ana kadar tutmak, gücü orada patlatmanızı sağlar.

## 3. Sigi (duruş) geçişleri tekme kadar önemli

Yeni başlayanlar tekmeye odaklanır, ama tekmeden sonraki inişte duruş (ap seogi, ap kubi seogi) tam oturmazsa bütün poomsae sallantılı görünür. Her tekmeden sonra ayağınızı doğru duruşa **tam** yerleştirin — bir sonraki tekniğe erken geçmeyin.

## Solo çalışma önerisi

- Aynı poomsae'yi üç kez art arda çalışın: birinci hız için, ikinci duruş netliği için, üçüncü kihap zamanlaması için
- Video çekip jumbi'deki duraklamanızı sayaçla ölçün — çoğu kişi bir saniyeden az durduğunu görünce şaşırır

> Poomsae bir koreografi değildir; her duruşun bir savunma/saldırı anlamı vardır. Anlamını bilmediğiniz bir hareketi hızlandırmak, sadece hatayı hızlandırmaktır.""",
    },
    {
        "username": "tatami-notlari",
        "title": "Iaido'da Nukitsuke: Hız Yanılsaması",
        "discipline": "iaido",
        "body": """Iaido'ya yeni başlayanların neredeyse hepsi aynı hatayı yapar: nukitsuke'yi (kını çekip kesme) hızlandırmaya çalışmak. Oysa ZNKR Seitei Iai'nin öğrettiği şey tam tersi bir sıra: önce doğru, sonra hızlı.

## Nukitsuke'nin dört bileşeni

Nukitsuke tek bir hareket gibi görünür ama aslında dört şeyin aynı anda uyumlu olmasını gerektirir:

1. **Saya biki** — kının kesişe karşı geri çekilmesi (kılıcı sıyırmak, itmek değil)
2. **Kılıcın açısı** — ağız kenarının (ha) doğru açıda hedefe gelmesi
3. **Kalça dönüşü** — gücün bilekten değil kalçadan gelmesi
4. **Göz hizası** — kesiş bitmeden önce hedefe kilitlenmiş bakış

Bu dördü aynı anda oturmadan hız eklemek, sadece düzensizliği hızlandırır — tecrübeli bir gözün en çok yakaladığı hata budur.

## Neden "yavaş olan hızlıdır"

Iaido'da gerçek hedef, düşmanı kesmeden önce görmeden hareket etmemektir (metsuke). Kesiş ne kadar keskin görünürse görünsün, saya biki geç kalmışsa veya açı bozuksa, gerçek bir kılıçla o kesiş işe yaramaz. Yavaş çalışıp dört bileşeni ayrı ayrı doğrulamak, hız gelince otomatik olarak doğru kalmanızı sağlar.

## Solo çalışma önerisi

- Nukitsuke'yi üçe bölerek çalışın: saya biki tek başına, açı tek başına, sonra ikisini birleştirip yavaş tam hareket
- Ayna karşısında kının ağzının (koiguchi) kesiş sırasında ne kadar döndüğünü izleyin — gereğinden fazla dönüyorsa kalçanız erken açılıyor demektir
- Chiburi ve noto'yu (kılıcı silme ve kına sokma) nukitsuke kadar ciddiye alın; iaido'da form, kesişle bitmez.

> Bir kılıç ustası kesişin hızından değil, kesişin gerekmediği anı bilmesinden tanınır.""",
    },
    {
        "username": "joryu",
        "title": "Aiki-jo'nun 20 Suburi'si: Aikidoyu Sopayla Anlamak",
        "discipline": "aikijo",
        "body": """Aiki-jo'ya yeni başlayanlar genelde aynı soruyu sorar: "Bu aikido mu, jodo mu?" Cevap ikisi de değil, ikisinin kesişimi. Aikido'nun kurucusu Morihei Ueshiba, kendi prensiplerini (irimi, tenkan, kokyu) bir sopa üzerinden somutlaştırmak için jo çalışmasını geliştirdi; öğrencisi Morihiro Saito bu çalışmayı Iwama'da sistematikleştirip bugün dünyada en yaygın öğretilen aiki-jo müfredatı hâline getirdi. Bu müfredatın omurgası 20 suburi'dir.

## Suburi neden "sopa sallamak" değildir

Yeni başlayanlar suburi'yi ısınma hareketi sanır. Oysa her suburi, boş elle yapılan bir aikido tekniğinin jo üzerinden tekrarıdır: tsuki (itiş) irimi'yi, uchi (vuruş) kesme hattını, kaeshi (dönüş) tenkan'ı öğretir. Jo elinizde olduğu için hata gizlenemez — dengesiz bir adım attığınızda sopanın ucu titrer, kalçanız geç döndüğünde vuruş hattı kayar. Boş elle fark etmeyeceğiniz bir dengesizliği jo hemen ele verir.

> Jo, aikidoyu büyüten bir mercek gibidir: gövdenizin yaptığı her küçük hatayı sopanın ucunda büyütüp size gösterir.

## 20'nin mantığı

Saito'nun sistemleştirdiği 20 suburi, tek tek ezberlenecek 20 ayrı hareket değil, birbirinin üzerine inşa edilen gruplardır: düz itişler (tsuki), kesme vuruşları (uchi), bunların geri dönüşleri (kaeshi) ve daha ileri kombinasyonlar. Sıralama bilinçlidir — her yeni suburi, bir öncekinin gövde mekaniğini bir adım ileri taşır. Bu yüzden 14. suburi'yi 3. suburi'yi atlayarak öğrenmeye çalışmak, temelsiz inşaata benzer.

Tam sıralama ve isimler öğrettiğiniz dojoya ve hangi çizgiyi (Iwama, Ki Society gibi) takip ettiğinize göre küçük farklar gösterebilir — bu yüzden burada tek tek listelemek yerine kendi hocanızın veya uygulamadaki kata kütüphanesinin verdiği sırayı esas almanızı öneririz.

## Solo çalışma önerisi

1. İlk beş suburi'yi bir ay boyunca günde beşer tekrar çalışın — hız değil, gövde-kalça-jo uyumu hedef
2. Her suburi'nin sonunda bir saniye durun (zanshin): jo'nun ucu titriyorsa denge tam oturmamış demektir
3. Ayda bir video çekip bir önceki ayla karşılaştırın; aiki-jo'da ilerleme haftalık değil aylık görülür

Dojoya gitmeden, sadece iki metrekarelik bir alanda bile bu 20 suburi'nin ilk birkaçıyla başlamak, aikidonun gövde mantığını anlamanın en doğrudan yollarından biridir.""",
    },
    {
        "username": "aksam-keiko",
        "title": "Jodo ve Jojutsu: Aynı Silah, İki Farklı Yol",
        "discipline": "jodo",
        "body": """Jojutsu'nun en bilinen geleneği, okulun kendi aktarımına göre 17. yüzyıl başında samuray Muso Gonnosuke'nin kurduğu Shinto Muso-ryu'dur — bu hikâye bu blogda daha önce de anlatıldı. Ama az bilinen şey şu: bugün "jodo" adıyla dünyada öğretilen şeyin büyük kısmı, o eski okulun kendisi değil, ondan 20. yüzyılda türetilmiş standart bir müfredat.

## Koryu'dan gendai'ye

Shinto Muso-ryu, klasik anlamda bir **koryu**'dur (eski okul): yüzlerce yıldır aynı hoca-öğrenci zinciriyle, değişmeden aktarılan bir gelenek. 1968'de Japonya Kendo Federasyonu (ZNKR), bu geleneğin içinden on iki temel kata seçip standartlaştırarak **Seitei Jodo**'yu oluşturdu — amaç, farklı dojolarda öğrenen kendocuların ortak bir dille jo çalışabilmesiydi. Bugün dünya çapında öğretilen jodonun büyük kısmı bu Seitei müfredatıdır; orijinal Shinto Muso-ryu'nun tamamı (60'tan fazla kata) hâlâ ayrı, daha derin bir çizgi olarak yaşıyor.

## Jo neden hep kazanır

Jodo kata'larının en çarpıcı özelliği şudur: neredeyse tüm kata'larda jo tarafı kazanır, kılıç tarafı kaybeder. Bu tesadüf değil — tarihsel olarak jonun kılıca karşı üstünlüğünü öğretmek üzere tasarlanmış bir sistem. Ama bu, kılıcın zayıf olduğu anlamına gelmez: kata'lardaki her hareket, jo'nun mesafe (maai) ve zamanlama avantajını nasıl kullandığını gösterir. Kılıç menzilde geç kalırsa veya açı hatası yaparsa, daha kısa ama daha çevik olan jo araya girer.

> Jodo'da kazanmak hız meselesi değildir — kılıcın açılmasını beklemek ve o an araya girmek meselesidir.

## Solo çalışma önerisi

- Kata'ları eşsiz çalışamıyorsanız bile, jo tarafının tek başına yaptığı adım-kalça-jo koordinasyonunu (kata'nın "iskeleti") tek başına tekrar edin
- Suburi'lerde açının netliğine odaklanın: jo'nun ucu hedefe tam kilitlenmeden vuruş bitmemelidir
- Seitei'nin on iki kata'sını sırayla değil, hangi temel prensibi öğrettiğine göre gruplandırıp çalışmak (tsuki grubu, uchi grubu gibi) ilerlemeyi hızlandırır

Kılıç ortağınız olmasa da, jo'nun tek başına attığı her adımda o hayali kılıcın nerede olduğunu hayal etmek — jodoyu koreografiden çalışan bir sisteme çevirir.""",
    },
    {
        "username": "yalniz-kilic",
        "title": "Kenjutsu Nedir, Kendo'dan Farkı Ne?",
        "discipline": "kenjutsu",
        "body": """"Kenjutsu mu çalışıyorsun, kendo mu?" — bu soruyu duymayan kenjutsu pratisyeni yoktur. İkisi de kılıç sanatı, ikisi de Japon kökenli, ama amaçları ve araçları kökten farklı.

## İki farklı hedef

**Kendo**, 20. yüzyılda spor olarak standartlaştırılmış bir disiplindir: bambu kılıç (shinai), koruyucu ekipman (bogu), sayılan vuruşlar ve karşılıklı serbest çalışma (jigeiko) üzerine kuruludur. Amaç, güvenli bir çerçevede rakibi "yenmek".

**Kenjutsu** ise Edo öncesi dönemden kalma **koryu** okullarının (Itto-ryu, Yagyu Shinkage-ryu, Katori Shinto-ryu gibi onlarca farklı gelenek) genel adıdır — gerçek savaş alanı için geliştirilmiş, kılıcın (bokken veya gerçek kılıç) doğrudan kullanıldığı, çoğunlukla önceden belirlenmiş kata'lar üzerinden aktarılan bir sistemdir. Serbest dövüş neredeyse hiç yoktur; her hareketin bir öncekiyle ve sonrakiyle kesin bir ilişkisi vardır.

## Neden kata, serbest çalışma değil

Gerçek bir kılıçla (veya onun ağırlığını taklit eden bir bokkenle) serbest dövüş yapmak güvenli değildir — bu yüzden kenjutsu, bilgiyi kata aracılığıyla aktarır. Kata, ezberlenmiş bir koreografi gibi görünse de aslında iki tarafın (kılıç tutan taraflardan biri genelde "kazanan" rolündedir) belirli bir mesafe, zamanlama ve niyet senaryosunu güvenli bir çerçevede tekrar tekrar çalışmasıdır. Tekrar sayısı arttıkça, kata'nın "koreografi" hissi kaybolur ve gerçek bir karşılaşmanın refleksine dönüşür.

> Kenjutsu'da rakip çoğu zaman hayalidir — ama niyetiniz gerçek olmalı. Sahte bir kesiş, kata'yı da sahteleştirir.

## Solo çalışma önerisi

- Suburi (tek başına kesiş tekrarı) kenjutsu'nun temelidir: her kesişte maai (mesafe) hayal edin — hayali rakip her zaman doğru mesafede olmalı
- Zanshin'i (kesiş sonrası tetikte kalma duruşu) ihmal etmeyin; kesiş bitince gevşemek, koryu geleneklerinde en sık eleştirilen hatadır
- Kata'nın adımlarını hızlandırmadan önce, her adımın "neden" o yönde olduğunu (hangi saldırıya karşılık geldiğini) anlamaya çalışın — anlamadan hızlandırılan kata, sadece hatayı hızlandırır

Bir dojo veya eğitmen bulmak kenjutsu için özellikle önemlidir — çoğu koryu, kata'ların doğru aktarımı için canlı bir öğretmen ister. Ama temel suburi ve duruş çalışması, bir bokken ve iki metrekarelik bir alanla her gün tek başına da ilerletilebilir.""",
    },
    # 2026-11-21 SEO yazıları (GSC sorgu talebi): docs/team/content/verified/2026-11-21-blog-bokken-kendo-tkd.md
    {
        "username": "suburi-defteri",
        "title": "Bokken Nedir? Tahta Kılıcın Katana, Iaito ve Shinai'den Farkı",
        "discipline": "bokken",
        "body": """**Bokken**, Japon kılıç sanatlarında çalışma için kullanılan tahta kılıçtır. Gerçek kılıcı taklit edecek biçimde, meşe gibi sert bir ağaçtan yapılır ve esas olarak kata çalışmasında kullanılır. Kendo'da Nippon Kendo Kata bokken ile çalışılır; aikido gibi başka Japon sanatlarında da yaygındır. "Bokken" ve "bokuto" aynı aracın iki adıdır; ikisi de "tahta kılıç" demektir.

## Neden tahta?

Bokken, kılıç tekniğini kata yoluyla öğrenmek için yapılmıştır; serbest dövüş silahı değildir. Eşli kata çalışmasının yanında tek başına suburi, yani kesiş tekrarı için de kullanılır.

## Katana, iaito ve shinai ile farkı

- **Katana:** Çelik gerçek kılıçtır; bokken onu taklit eder.
- **Shinai:** Kendo'nun bambu kılıcıdır. Dört şeritten yapılır ve koruyucu ekipmanla (bogu) karşılıklı vuruş çalışmasında kullanılır. Bokken sert tahta olduğu için karşılıklı serbest vuruşta değil, kata'da kullanılır.
- **Iaito:** Iaido çalışması için özel olarak üretilen, gerçek kılıcın metal bir taklididir; çelikten yapılmaz ve kesmez. Iaido'da kata, gerçek kılıçla ya da iaito ile, kılıcı kınından çekip geri koyarak çalışılır.

## Nasıl seçilir? Genel ölçütler

Marka önermiyoruz; aşağıdakiler ölçüt olarak yeterli:

- **Ağaç:** Bokken meşe gibi sert ağaçlardan yapılır. Kırmızı meşenin mi beyaz meşenin mi daha sağlam olduğu konusunda kaynaklar hemfikir değil; bu kaynakların çoğu satıcı olduğu için kesin hüküm vermiyoruz.
- **Boy ve şekil:** Çalışacağın sanata göre değişebilir. Hocana ya da kulübüne hangi bokken'i kullandıklarını sor.

## Tek başına başlarken güvenlik

Tahta olsa da bokken sert bir araçtır. Geniş, boş bir alanda çalış, çevreyi kontrol et ve ısın. Eğitmenin varsa ona danış.

## Nereden başlamalı?

Bu sitede şunlar var:

- [Bokken rehberi](/guide/bokken): duruşlar, kesiş mantığı ve program önerisi.
- [30 Günde Bokken Suburi programı](/programs/30-day-bokken-suburi): günlük kısa plan.
- Kata sayfaları: [Aiki-ken suburi 1 (shomen)](/kata/bokken-shomen-suburi) ve [Happo giri](/kata/bokken-happo-giri) ile başlayabilirsin.

Bu hafta için somut bir öneri: her gün 10 dakika, yalnız tek bir kesiş (shomen) çalış; her tekrarda kılıcın ucunun hedefte durup durmadığına bak.

## Kaynaklar

- Nippon Budokan, Kendo Shidosho, Bölüm II "Kendo no kihon to shido" (木刀 bölümü): https://nipponbudokan.or.jp/pdf/shidosho/kendo/Kendo-02.pdf
- All Japan Kendo Federation, "Knowledge": https://www.kendo.or.jp/en/knowledge/
- All Japan Kendo Federation, Iaido'da nihonto ve mogito kullanımı el kitabı: https://www.kendo.or.jp/wp/wp-content/uploads/2022/02/iaido-nihonto-mogito-toriatsukai.pdf
- FIK, Regulations of Kendo Shiai and Shinpan (2021): https://kendo.rs/files/202107-Regulations-of-Kendo-Shiai-and-Shinpan.pdf
- Takemusu Iwama Aikido, aiki-ken suburi: https://takemusu-iwama-aikido.org/?p=305
- Wikipedia, "Bokken": https://en.wikipedia.org/wiki/Bokken""",
    },
    {
        "username": "yalniz-kilic",
        "title": "Kendo Nedir? Shinai, Bogu, İppon ve Nippon Kendo Kata'ya Giriş",
        "discipline": "kendo",
        "body": """**Kendo**, koruyucu zırh (bogu) giyen iki kişinin bambu kılıçla (shinai) karşılıklı vurduğu Japon kılıç sporudur; aynı zamanda zihni ve bedeni geliştirmeyi hedefleyen bir budo, yani savaş yolu olarak tanımlanır. Kendo sık sık kenjutsu ile karıştırılır; o konu için [Kenjutsu Nedir, Kendo'dan Farkı Ne?](/blog/kenjutsu-nedir-kendo-dan-farki-ne-4c99c1) yazımıza bak. Bu yazı kendo'nun kendisini anlatıyor.

## Ekipman: shinai ve bogu

- **Shinai:** Kendo'nun kılıcı. Dört şeritten oluşur; bambudan ya da All Japan Kendo Federation'ın onayladığı sentetik (karbon) malzemeden yapılabilir.
- **Bogu (kendo-gu):** Dört parçadan oluşur: men (baş), kote (el ve ön kol), do (gövde) ve tare (bel).

## İppon nasıl alınır?

Kendo'da puan "ippon"dur ve her vuruş puan değildir. FIK kurallarına ve AJKF hakem el kitabına göre geçerli vuruş (yuko-datotsu) şu koşulların hepsini ister: rakibin kendo-gu'sunda belirlenmiş bir hedefe isabetli vuruş ya da saplama; dinç bir ruh hâliyle ve doğru duruşla; shinai'nin vuruş bölümüyle ve doğru açıyla (hasuji); ardından zanshin, yani vuruş sonrası beden ve zihin tetikte kalma hâli.

Vuruş iki durumda puan sayılır: üç hakemden ikisi ya da üçü geçerli işareti verirse, ya da biri geçerli işareti verip diğer ikisi çekimser kalırsa. Hafif bir vuruş bile teknik kalitesi yüksekse ippon olabilir; el kitabı "hafif olduğu için geçersiz" varsayımına karşı uyarır.

Hedef bölgeler dörttür: kafa (men), bilek ve ön kol (kote), gövde (do) ve boğaz (tsuki).

## Nippon Kendo Kata nedir?

Nippon (Nihon) Kendo Kata, yedi tachi (uzun kılıç) ve üç kodachi (kısa kılıç) kata'sından oluşur. Kata'lar 1912'de belirlendi; açıklamalarına 1917'de ve 1933'te ekler yapıldı. Bu yüzden kaynaklarda bazen 1933 de geçer; bugün bu eklerle birlikte oluşan metin esas alınır. Kata bokken ile, uchidachi ve shidachi adlı iki rolde iki kişiyle çalışılır.

Sitede ilgili sayfalar: [Kendo Kata 1 (Ipponme)](/kata/kendo-kata-1), [Kata 2](/kata/kendo-kata-2) ve [Kata 7 (Nanahonme)](/kata/kendo-kata-7); kodachi için [Kodachi Kata 1](/kata/kendo-kodachi-1). Genel çerçeve için [kendo rehberi](/guide/kendo).

## Türkiye'de nasıl başlanır?

Kendo, genelde bir dojo'da ve eğitmen eşliğinde öğrenilir. Türkiye'de başlamak için yerel bir kendo kulübü ya da dojo bulup deneme dersi istemek en sağlıklı yoldur; ekipmanı ilk derslerde alma, shinai'yi ve bogu'yu kulüpten sorarak tedarik et.

Bu hafta için somut bir öneri: Dojo bulana kadar, sitedeki [shomen suburi sayfasıyla](/kata/kendo-shomen-suburi) her gün 30 tekrar çalış.

## Kaynaklar

- All Japan Kendo Federation, "Knowledge": https://www.kendo.or.jp/en/knowledge/
- FIK, Regulations of Kendo Shiai and Shinpan (2021): https://kendo.rs/files/202107-Regulations-of-Kendo-Shiai-and-Shinpan.pdf
- All Japan Kendo Federation, Handbook for Kendo Shiai and Shinpan Management: https://www.kendo.or.jp/wp/wp-content/uploads/2021/10/Handbook_for_Kendo_Shiai_and_Shinpan_Management.pdf
- Nippon Budokan, Kendo Shidosho, Bölüm II: https://nipponbudokan.or.jp/pdf/shidosho/kendo/Kendo-02.pdf
- Keio Üniversitesi, beden eğitimi ders izlencesi (Nippon Kendo Kata): https://ipe.hc.keio.ac.jp/%E6%97%A5%E5%90%89%E5%89%A3%E9%81%93%EF%BC%88%E6%A4%8D%E7%94%B0%EF%BC%892
- Budo notes, Nihon Kendo Kata önsözü: https://rickardvh.github.io/budo-notes/kendo/nihon_kendo_kata/preface.html""",
    },
    {
        "username": "poomsae-calismasi",
        "title": 'Taekwondo Temel Terimler Sözlüğü: Ap Chagi, Dwit Chagi, Momtong Jireugi, Olgul Makki ve Daha Fazlası',
        "discipline": "taekwondo",
        "body": """Taekwondo terimleri dört ana ailede toplanır: **chagi** (tekme), **jireugi** (yumruk), **makki** (blok) ve **seogi** (duruş). Terimin ilk kısmı yönü ya da hedefi, ikinci kısmı teknik ailesini söyler; yani "ap chagi" ön tekme, "momtong jireugi" orta seviyeye (gövdeye) yumruktur. Bu sözlük Kukkiwon tarzı taekwondo terimlerini, World Taekwondo poomsae kurallarındaki yazımları esas alarak verir.

Önemli bir not: Kukkiwon'un revize Taekwondo Ders Kitabı'nın İngilizce basımı 2022'de yayımlandı; İngilizce metin, terimlerin romanizasyonuyla birlikte, tutarlılık için uzmanlarca gözden geçirildi. Kullandığımız yazımlar kitapla birebir aynı olmayabilir; aşağıda farkları belirttik.

## Teknik aileler

- **Chagi:** Tekme teknikleri ailesi.
- **Jireugi:** Yumruk teknikleri ailesi.
- **Makki (bazı kaynaklarda makgi):** Savunma, yani blok teknikleri ailesi.
- **Seogi:** Duruşlar.

## Tekmeler (chagi)

- **Ap chagi:** Öne tekme. Sitede: [Ap chagi](/kata/tkd-ap-chagi).
- **Dwit chagi:** Geri tekme. Yazım farkı: "dwi chagi" olarak da geçer. Sitede: [Dwit chagi](/kata/tkd-dwit-chagi).
- **Naeryo chagi:** Baltalama tekmesi (axe kick). "Naeryeo chagi" olarak da yazılır. Sitede: [Naeryo chagi](/kata/tkd-naeryo-chagi).

## Yumruk ve bloklar

- **Momtong jireugi:** "Momtong" orta seviye, yani gövde hizası demektir; momtong jireugi gövdeye yumruktur. Sitede: [Momtong jireugi](/kata/tkd-momtong-jireugi).
- **Olgul makki:** Yüz hizasına yönelik yüksek blok. "Eolgul makki" ya da "olgul makgi" olarak da yazılır. Sitede: [Olgul makki](/kata/tkd-olgul-makki).

## Duruş (seogi)

- **Ap seogi:** Yürüyüş duruşu. Sitede: [Ap seogi](/kata/tkd-ap-seogi).

## Poomsae ve Taegeuk

**Poomsae**, taekwondo'nun önceden belirlenmiş teknik dizilerine verilen addır. Kukkiwon'un renkli kuşak formları Taegeuk serisidir ve sekiz bölümden oluşur (il jang'dan pal jang'a); siyah kuşak (Yudanja) formları Koryo, Keumgang ve Taebaek ile başlar.

**Taegeuk Il Jang** ilk Taegeuk'tür. Kukkiwon, bu formu gök ya da cennet anlamındaki Keon üçgramı ile ilişkilendirir ve "her şeyin başlangıcını işaret eden enerji" olarak anlatır; ilk poomsae'nin temel hareketleri doğru anlamaya ve beceri kazanmaya yönelik olduğunu söyler. "Il" Sino-Kore sayı sisteminde 1'dir, "jang" kabaca "bölüm" demektir. Sitede: [Taegeuk Il Jang](/kata/tkd-taegeuk-1).

## Romanizasyon farkları: neden bu kadar çok yazım?

Korece'nin Latin harfleriyle yazımı tek tip değildir. Aynı terim kaynaklara göre makki ya da makgi, naeryo ya da naeryeo, dwit ya da dwi, olgul ya da eolgul yazılabilir. Arama yaparken tüm biçimleri dene; antrenmanda ise bağlı olduğun okulun yazımını izle.

Bu hafta için somut bir öneri: Ap seogi'de durup ap chagi, ardından momtong jireugi'yi ayrı ayrı, her biri 10 tekrar çalış ve her terimi yüksek sesle söyle.

Isınmadan çalışma, tekme çalışmalarında kasları zorlama; öğretmenin varsa ona danış.

## Kaynaklar

- Kukkiwon, "Kukkiwon Holds Taekwondo Textbook Launch Ceremony" (2022): https://kukkiwon.or.kr/eng/board/read?boardManagementNo=49&boardNo=1701&menuLevel=2&menuNo=91
- Kukkiwon, "Taegeuk 1 Jang": https://www.kukkiwon.or.kr/eng/board/read?boardManagementNo=55&boardNo=1347&menuLevel=3&menuNo=72
- World Taekwondo Federation, Poomsae Competition Rules & Interpretation (2014): https://www.taekwondo.dk/files/Dokumenter/Statisk/Final_Poomsae_Competition_Rules_and_Interpretation_20140319.pdf
- British Taekwondo, Poomsae Competition Rules (2025): https://www.britishtaekwondo.org.uk/wp-content/uploads/2025/11/BT-Poomsae-Competition-Rules-June-2025-1.pdf
- British Taekwondo, "What Poomsae do I learn?": https://www.britishtaekwondo.org.uk/what-will-i-learn/
- Stanford Taekwondo, Korean Terminology: https://web.stanford.edu/group/Taekwondo/Terminology""",
    },
]


async def main() -> None:
    async with async_session() as db:
        users: dict[str, User] = {}
        for spec in USERS:
            existing = (
                await db.execute(select(User).where(User.username == spec["username"]))
            ).scalar_one_or_none()
            if existing:
                users[spec["username"]] = existing
                print(f"var: {spec['username']}")
                continue
            user = User(
                email=f"{spec['username']}{DEMO_EMAIL_SUFFIX}",
                password_hash=await hash_password(secrets.token_urlsafe(24)),  # giriş yapılamaz
                lang="tr",
                username=spec["username"],
                display_name=spec["display_name"],
                bio=spec["bio"],
                discipline=spec["discipline"],
                is_public=False,  # yazı sahibi (FK) olarak gerekli; kamuya açık gösterilmez
                referral_code=secrets.token_hex(5),
            )
            db.add(user)
            await db.flush()
            users[spec["username"]] = user
            print(f"eklendi: {spec['username']}")

        for spec in POSTS:
            existing = (
                await db.execute(select(Post.id).where(Post.title == spec["title"]))
            ).scalar_one_or_none()
            if existing:
                print(f"yazı var: {spec['title']}")
                continue
            author = users.get(spec["username"])
            if author is None:
                # Bu yazının yazarı USERS listesinde değil (ör. gerçek sahip
                # hesabı "joryu") — kendi kaydını yapmış mı diye DB'den bak.
                author = (
                    await db.execute(select(User).where(User.username == spec["username"]))
                ).scalar_one_or_none()
            if author is None:
                print(f"atlandı (kullanıcı '{spec['username']}' henüz kayıtlı değil): {spec['title']}")
                continue
            db.add(
                Post(
                    user_id=author.id,
                    slug=_slugify(spec["title"]),
                    title=spec["title"],
                    body=spec["body"],
                    discipline=spec["discipline"],
                )
            )
            print(f"yazı eklendi: {spec['title']}")
        await db.commit()


if __name__ == "__main__":
    asyncio.run(main())
