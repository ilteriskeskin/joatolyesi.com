# Backlog

PO önceliklendirir. Puan = (Etki × Güven) / Emek, her biri 1-5. Yeni fikir
eklenebilir; tamamlanan iş `[x]` ile işaretlenip rapora bağlanır.

## Yön (PO kararı, 2026-11-05) — 2 haftalık büyüme hamlesi

Teşhis: 10 gerçek kullanıcı, haftalık aktif ~0; Instagram videoları 138k izlenmeye kadar çıkıyor ama siteye ~5 oturum geliyor. Darboğaz ürün cilası değil, **teklif + dağıtım**. Bundan sonra her sprint işi bir büyüme hipotezine ve bir metriğe bağlanır. Hijyen/bakım işleri yalnız bir büyüme işini engelliyorsa seçilir.

Sıra:
1. **B-20** 30 günlük jo programı ücretsiz + Instagram açılış sayfası (sprint 2026-11-05b).
2. **B-21** Instagram kampanyası (growth-marketer taslak → İlteriş paylaşır, 14 gün).
3. **B-22** Program e-posta dizisi: kayıt/enroll sonrası gün 1, 3, 7 hatırlatma ("dün kaldığın gün"). Resend çalışıyor.
4. ~~B-23 Hoca/dojo pilotu~~ → **ertelendi (İlteriş 2026-11-06: anlaşılmış dojo yok).** Yerine B-33/B-35 öğrenme yolu tavsiyeleri (aşağıda).
5. B-07, B-08, B-13 (organik kanal) bunlardan sonra.

Hipotez (B-20/21): Instagram'dan gelen ziyaretçiye somut, ücretsiz bir 30 günlük hedef sunulursa kayıt ve 7. gün geri dönüş artar.
Ölçüt (14 gün): GA4 `sign_up` (utm_source=instagram), `program_enroll`, `program_day_complete` day≥7. Eşikler kampanya taslağında.

## Ölçüm (önce bunlar — ölçemediğini büyütemezsin)

- [x] **B-01 GA4 dönüşüm olayları.** `sign_up`, `practice_logged`, `share_card`, `pwa_install` olaylarını gtag ile gönder (yeni tracker yok, mevcut GA4). Sorumlu: developer. Puan 5×5/1. _✓ Sprint 2026-11-03 (dalda, deploy bekliyor)._
- [x] **B-02 `scripts/weekly_metrics.py`.** DB'den haftalık aktif pratisyen, yeni kayıt, 7. gün geri dönüş, kayıttan ilk seansa dönüşüm hesaplar. Demo hesapları hariç tutar. İlteriş sunucuda tek komutla çalıştırıp çıktıyı METRICS.md'ye yapıştırır. Sorumlu: developer. Puan 5×5/2. _✓ Sprint 2026-11-03 (dalda, deploy bekliyor)._

## Dürüstlük / güven

- [x] **B-03 Demo hesaplar — KARAR: (b).** _✓ Sprint 2026-11-04 (dalda, deploy bekliyor). Kalan içerik işi B-16'da._ _(Karar 2026-11-03'te başka bir Claude oturumu üzerinden iletildi; İlteriş teyit etsin.)_ `scripts/seed_blog.py` + `backfill_practice.py`, gerçek kişi gibi görünen 7 örnek profil (uydurma seri, kuşak, takip ve blog yazısı) oluşturuyor ve bunlar sitede "örnek" olarak etiketlenmiyor. Ziyaretçiyi yanıltır ve keşfedilirse güveni zedeler. Seçenekler: (a) profillerde ve yazılarda görünür "örnek profil" etiketi, (b) yazıları "Joryu Ekibi" yazarına taşıyıp profilleri gizlemek. Ekip önerisi: (b). Sorumlu: PO raporda sorar, developer uygular.

## Büyüme

- [x] **B-04 Instagram → site hunisi.** @joryu.art büyük izlenmeler alıyor ama GA'da Instagram'dan yalnız ~5 oturum geliyor. Bio link (`?src=ig`) + reels CTA'sı + linkin açıldığı sayfanın içerikle eşleşmesi (ör. bir jo videosu → `/kata` aiki-jo). Sorumlu: growth-marketer (taslak) → İlteriş (paylaşım). Puan 5×4/1. _✓ Taslak: docs/team/marketing/2026-11-03-instagram-hunisi.md._
- [x] **B-05 SEO anahtar kelime haritası.** _✓ Taslak 2026-11-04: docs/team/marketing/2026-11-04-seo-haritasi.md (title önerileri sonraki developer işinde uygulanacak)._ Mevcut kata/teknik/rehber sayfaları için hedef sorgu (TR+EN), rakip durumu, title/meta/H1 önerisi. Sorumlu: growth-marketer. Puan 4×4/2.
- [x] **B-06 Teknik SEO.** _✓ 2026-11-04 (f6a0cd4, dalda). Kalan: B-05 title önerileri, sitemap'e blog yazıları (B-18)._ Kata detay sayfalarında title/meta/canonical/hreflang, JSON-LD (Article/BreadcrumbList), iç linkleme (blog → kata, rehber → kata). Sorumlu: developer. Puan 4×4/2.
- [ ] **B-07 Landing hemen çıkma oranı (%66-75).** Hero'yu ziyaretçinin geldiği niyete göre bölmek, kayıt olmadan denenebilen bir "bugünün antrenmanı" demosu. Sorumlu: growth-marketer (copy) + developer. Puan 3×3/2.
- [ ] **B-08 Reddit/forum fayda gönderileri.** r/aikido, r/kendo, r/iaido için kurallara uygun, değer odaklı 3 gönderi taslağı. Sorumlu: growth-marketer → İlteriş. Puan 3×3/1.

## Elde tutma (geri gelen kullanıcı ≈ 0)

- [x] **B-09 İlk seans akışı.** _✓ Sprint 2026-11-04 (dalda, deploy bekliyor)._ Kayıttan sonra 60 saniyede ilk pratik kaydı: varsayılan branş programı, "bugün 10 dk şunu çalış" kartı. Sorumlu: PO (tasarım) + developer. Puan 4×3/3.
- [x] **B-10 Hatırlatmalar gerçekten gidiyor mu?** _✓ 2026-11-03: Resend domain doğrulanmış, mailler geliyor (başka bir Claude oturumu üzerinden iletildi; İlteriş teyit etsin)._ TODO.md'ye göre Resend domain doğrulaması (SPF/DKIM) bekliyor olabilir. Doğrulanmadıysa hatırlatma ve haftalık özet mailleri hiç gitmiyor. Sorumlu: İlteriş (10 dk kontrol). Puan 5×3/1.

## İçerik (her biri: content-writer → fact-checker → developer)

- [ ] **B-11 TODO §3b araştırma listesi:** 13 no jo kata adımları, 31 no jo bölüm dökümü, aiki-ken 2-7 suburi tanımları. Yalnız güçlü kaynakla.
- [ ] **B-12 Mevcut içerik denetimi:** _2026-11-05: jo yazısında 3 iddia denetlendi, üçü düzeltme gerektirdi → content/verified/2026-11-05-jo-yazisi-duzeltme.md (seed'e uygulanması B-19)._ guide_content.py ve blog yazılarındaki iddiaların örneklem denetimi (fact-checker, her sprint 3 iddia).
- [ ] **B-13 SEO odaklı rehber yazıları:** B-05 haritasındaki en iyi 5 sorgu için birer sayfa.

## GSC bulguları (2026-11-12, bkz. marketing/2026-11-12-gsc-analizi.md)

- [ ] **B-37 En çok gösterim alan 15 sayfayı derinleştir.** _2026-11-24: 14/15 (blog/jo-nedir TR title/meta, BLOG_SEO override; a2b9c0b). Kalan: kendo-kodachi-1 (ertelendi)._ _2026-11-23: 13/15 (guide/bokken, guide/kendo, guide/taekwondo TR+EN title/meta; 0b90428). Kalan: blog/jo-nedir, kendo-kodachi-1 (ertelendi). Rehber içerik denetim adayları: 2026-11-23 raporu._ _2026-11-22: 10/15 (Heian Godan TR+EN; 54aa023). Kalan: guide/bokken, blog/jo-nedir, kendo-kodachi-1 (ertelendi), guide/kendo, guide/taekwondo._ _2026-11-21: 9/15 (gyaku tsuki, shuto uchi, Heian Sandan, Tekki Shodan, Jion; TR+EN tam; df65975). Ayrıca EN canonical/hreflang düzeltildi (a5bcfbe)._ _2026-11-13: 4/15 (dwit chagi, zenkutsu dachi, naeryo chagi, kiba dachi; f5ef0df). kendo-kodachi-1 ertelendi (yetersiz kaynak). EN'de yalnız özet var, adım/hata EN metni sonraki tur._ 1. sayfadayız (poz. 5–9) ama TO ≈ %0. "Nedir / nasıl yapılır / sık hata" bölümleri, soruya cevap veren title ve meta. content-writer → fact-checker → developer, sprint başına 5 sayfa. Ölçüt: 4 hafta sonra TO %2. Puan 5×4/2.
- [x] **B-38 Karate ve taekwondo yeniden seçilebilir.** _✓ 2026-11-12 (dalda, QA GEÇTİ, testler 148/148)._ İlteriş kararı 2026-11-12, gösterimlerin %54'ü bu branşlardan. Kayıt, profil, pratik, kata listesi ve rehber dizini. (Sitemap'te zaten vardı.) Sorumlu: developer → qa-reviewer.
- [ ] **B-39 Karate ve taekwondo videoları.** _İlteriş 2026-11-12: içerikler doğru; menüden kaldırma sebebi videoların eksik olmasıydı._ _2026-11-20: ilk 15 sayfa için 7 aday çıktı, fact-checker kaynak doğrulanamadığı için 7'sini de reddetti (`marketing/2026-11-20-b39-video-adaylari.md`). Sonraki tur yalnız resmî federasyon kanallarında aranacak._ Video, YouTube embed olarak admin panelinden girilir (`kata.video_url`); seed'de karate/tkd için video eşlemesi yok. Prod'da hangi sayfada video olduğunu ekip göremiyor. Akış: (1) İlteriş, admin'den video olan karate/tkd slug'larının listesini verir ya da ekip boş varsayar; (2) growth-marketer en çok gösterim alan sayfalardan başlayarak, partide 15 sayfa olacak şekilde aday YouTube videoları önerir. Yalnız resmî ya da tanınmış kaynaklar kabul edilir (federasyon veya köklü dojo kanalı) ve embed'e izin veren videolar seçilir. Çıktı `docs/team/marketing/` altında slug → video id → kanal tablosu. (3) fact-checker kaynağın güvenilirliğini ve video başlığının slug ile eşleşmesini kontrol eder. Hareketin doğruluğunu ekip izleyemez, bunu **İlteriş izleyip onaylar** (İlteriş 2026-11-12: onay ondan; aday listesi rapora "İlteriş aksiyonu" olarak yazılır, onay gelmeden seed'e girmez). (4) Onaylananlar `AIKIJO_VIDEOS` düzeninde seed'e eklenir (admin değeri önceliklidir). Sahte ya da uydurma video id'si yazılmaz.
- [x] **B-40 Teknik/kata detay sayfasının tasarımı.** _✓ 2026-11-13 (f5ef0df, dalda, QA GEÇTİ, testler 154/154)._ _İlteriş 2026-11-12._ Şu anki sayfada 1–2 cümle ve video ya da "yakında" kutusu var. Yeni düzen mobil öncelikli olacak: video, "Nedir", "Nasıl yapılır" (adımlar), "Sık hatalar", "İlgili teknikler" (iç linkler). Videosu olmayan sayfa da dolu görünmeli. İçerik migration'sız tutulmalı (ör. `guide_content.py` gibi slug'a göre bir içerik modülü). Bölümü olmayan sayfa eski görünümle çalışır. Title/meta, B-37 içeriğinden üretilir. Sorumlu: developer → qa-reviewer. B-37 bu şablonun içeriğidir.

## Arama

- [ ] **B-14 Site içi arama.** `/kata?q=` üzerinden kata + teknik + rehber + blog araması; Postgres full-text (unaccent / `simple` config). Yeni servis ya da bağımlılık yok. Sorumlu: developer → qa-reviewer.

## İçerik düzeltmeleri

- [ ] **B-15 Aiki-jo happo giri girişi.** İlteriş 2026-11-04'te teyit etti: kendi jo çizgisinde happo giri yok. Fact-checker da jo için kaynak bulamadı (bokken happo giri doğrulandı). Kaynaksız iki ifade ("kuzeyden saat yönünde", "en iyi ısınma") kaldırıldı. Kalan iş: `aikijo-happo-giri` girişini (seed + guide_content aiki-jo kata listesi) tamamen kaldırmak ya da bokken girişine yönlendirmek. Seed upsert silme yapmıyor; DB satırı ve ona bağlı pratik kayıtları için güvenli bir yol gerekiyor (gizleme bayrağı ya da migration). Ayrıca 13 no jo EN özetindeki "happo-style turns" ifadesini denetle. Sorumlu: fact-checker → developer.

- [x] **B-16 Blog gövdelerinde demo kişiye ait birinci şahıs ifadeler.** Örn. jo yazısındaki "Benim için cevap basit…" cümlesi artık "Joryu Ekibi" imzasıyla tutarsız. content-writer nötrleştirir → fact-checker → developer. Seed mevcut yazıyı güncellemediği için prod satırı için tek seferlik UPDATE gerekir (İlteriş). _✓ 2026-11-04 jo yazısı (a571ef9); prod SQL İlteriş'te. Karate/taekwondo yazıları kalıyor (İlteriş kararı)._ Kapsam dışı jo iddiaları (128 cm, 20 suburi vb.) audit-log'da sonraki denetim adayı.

- [x] **B-19 Jo yazısı düzeltmelerini uygula.** _✓ 2026-11-05 (229cbe5); prod SQL İlteriş'te._ content/verified/2026-11-05-jo-yazisi-duzeltme.md (satır 45, 54, 58, 202) seed_blog.py'ye; prod için idempotent UPDATE SQL (İlteriş çalıştırır). Sorumlu: developer → qa-reviewer.

## Büyüme hamlesi (2026-11-05)

- [x] **B-20 30 günlük jo programı ücretsiz.** _✓ 2026-11-05 (4abea57, 380ce28); program metni fact-check ile düzeltildi; prod SQL İlteriş'te. Küçük not: 4. haftada ilk gün suburi 20, sonra 19 geliyor (yorumdaki sıranın tersi) — sonraki içerik turunda düzeltilebilir._ Pro kapalıyken program giriş yapan herkese açık; `/programs/30-day-jo-suburi` ziyaretçiye açık açılış sayfası + kayıt CTA'sı (`next` ile geri dönüş); gün → kata linkleri; GA4 `program_enroll`, `program_day_complete`. Sorumlu: developer → qa-reviewer.
- [x] **B-24 Program içinde hareket videoları ve program bütünlüğü.** _✓ 2026-11-05 (25b8a92)._ Gün sayfasında odak suburi'nin videosu ve açıklaması, tekrar gününde haftanın videoları, takvim kilidi, tamamlamada PracticeLog, açılış sayfasında 1. gün önizlemesi + "hocadan öğrenmiş olmalısın" notu.
- [x] **B-25 Programın keşfedilebilirliği ve dashboard sadeleştirme.** _✓ 2026-11-05 (cb0eb1e)._
- [x] **B-26 Landing gün sayacı doğrulaması.** _İlteriş 2026-11-05: doğru (aralıksız çalışıyor). Uygulamadaki serisi `scripts/backfill_practice.py` ile doldurulacak._ Hero'da "452 gün aralıksız çalışmış bir pratisyenden" sayısı `PRACTICE_START=2025-08-11`'den hesaplanıyor (render.py), DB'den değil. İlteriş gerçekten aralıksız çalıştıysa doğru; değilse ya sahip hesabının gerçek serisine bağlanmalı ya da kaldırılmalı. Karar İlteriş'te.
- [ ] **B-21 Instagram 30 gün kampanyası.** _2026-11-08: taslak yeni çerçevede hazır (`docs/team/marketing/2026-11-05-30-gun-jo-kampanyasi.md`); paylaşım İlteriş'te._ Bio, 14 günlük takvim, pin yorumlar, DM şablonu, UTM. Sorumlu: growth-marketer → İlteriş.
- [x] **B-22 Program e-posta dizisi.** _✓ 2026-11-06 (c60a705); yalnız hatırlatması açık kullanıcıya; migration 0012, deploy İlteriş'te._ Gün 1/3/7 hatırlatma; kaldığı güne link. Sorumlu: developer.
- [ ] **B-23 Hoca/dojo pilotu.** _Ertelendi 2026-11-06: anlaşılmış dojo yok. Bir dojo anlaşırsa geri gelir._ Grup + haftalık ödev + öğrenci ilerleme görünümü. Sorumlu: PO (tasarım) + developer.

## Günlük platform (İlteriş vizyonu, 2026-11-05): "Dövüş sanatçılarının her gün açtığı platform"

İlke: düzenliliği ödüllendir, cezalandırma; her gün girmek için *faydalı* bir sebep ver (bildirim spam'i değil).

- [x] **B-27 Seri "2 günde 1" + kuşak eşikleri yarıya + hatırlatmalar varsayılan açık (yeni kayıtta) + abonelikten çık + Günün tekniği kartı.** _✓ 2026-11-05 (ceac461)._
- [ ] **B-28 Seans notu / antrenman günlüğü.** Kayda kısa not ve "bugün ne çalıştın" etiketleri; geçmişte arama. Dojo sonrası not alma alışkanlığı en güçlü günlük sebep.
- [x] **B-29 Haftalık meydan okuma.** _✓ 2026-11-21 (a5bcfbe): dashboard kartı, branşta herkese aynı teknik, 3 gün hedefi, migration yok._ Her hafta bir teknik ("bu hafta: kaeshi tsuki, 5 gün"). Katılanlar listesi yalnız gerçek kullanıcılar, sahte katılım yok.
- [x] **B-30 Takip akışı.** _✓ 2026-11-21 (a5bcfbe): dashboard'da takip edilen açık profillerin son 7 günü. "Tebrik" tepkisi yapılmadı (migration ister), sonraki iş._ Takip ettiklerinin bugünkü pratikleri (açık profiller), "tebrik" tepkisi. Topluluk sayfasını günlük sebebe çevirir.
- [x] **B-31 Günün ipucu.** _✓ 2026-11-12 (0c8cae9, dalda): 7 düzeltme uygulandı, teyitsiz #10 Dokkōdō kaldırıldı (20 madde); dashboard kartı, GA `tip_card_click`. Testler 148/148._ tips_content.py içeriği dashboard'da günlük döner (fact-check edilmiş içerik).
- [x] **B-32 Push bildirimleri.** _✓ 2026-11-09 (f7d0306, dalda; ilk gerçek pratik kaydından sonra kapatılabilir kart, GA push_prompt_*)._ Altyapı var (push.py, VAPID). İzin isteme anını iyileştir: ilk pratik kaydından sonra sor, sayfa açılışında değil.
- [ ] ~~B-23~~ ertelendi; vizyonun ikinci ayağı şimdilik topluluk (B-29/B-30) + program tavsiyeleri (B-33/B-35).

## Bakım

- [x] **B-36 Sitemap testi kırık.** _✓ 2026-11-10 (4ed7ab6, dalda); prod BASE_URL İlteriş kontrol etti 2026-11-13: kök neden testin `.env`'deki BASE_URL'e bağlı olmasıydı (varsayılan localhost:8000). conftest'te BASE_URL sabitlendi; temiz ortamda 145/145._ Sorumlu: developer.

- [x] **B-17 Test izolasyonu.** _✓ 2026-11-05 (dalda; seed edilen test kullanıcıları teardown'da siliniyor, aynı DB'de 11 koşu yeşil)._ `tests/test_demo_hidden.py::test_demo_hidden_from_public_surfaces` aynı test DB'sinde ikinci koşuda düşüyor (`weekly_leaders` önceki testlerin verisini görüyor). Sorumlu: developer.
- [x] **B-18 Sitemap'e blog yazıları.** _✓ 2026-11-04 (81facbd, dalda); karate/taekwondo da dahil edildi (132e99a, İlteriş kararı)._ Sitemap blog yazılarını içermiyor; karate/taekwondo kata sayfaları da yok (İlteriş kararı bekliyor). Sorumlu: developer. Puan 4×4/1.

## Öğrenme yolu (İlteriş kararı, 2026-11-06)

İlteriş: "Şimdilik anlaştığım bir dojo yok. Herkesin hocası kendisi ve joatolyesi içindeki topluluk. Bir hareket en az 10 tekrar yapılmalı. Herkes öğrenmeye temel vuruşlardan başlamalı ve vuruşlar tamamlanmadan katalar çalışılmamalı."

**Konumlandırma değişti.** 2026-11-05 PO kararında "program hareketleri öğretmiyor; hocadan öğrenmiş olmalısın, 'hocasız' denmez" deniyordu. Bu karar artık geçersiz. Yeni çerçeve: kendi kendine öğrenme + topluluk desteği, temelden başlayarak. Ancak güvenlik notu kalır (ısınma, yavaş başla, ağrıda dur). "Hocaya gerek yok" gibi bir vaat de verilmez; dürüst ifade "hocan yoksa buradan, temelden başla" olur. Kampanya taslağı (B-21) ve program açılış sayfası metni buna göre güncellenmeli (content-writer → fact-checker).

**Revizyon (İlteriş, 2026-11-06, aynı gün):** Tekrar sayacı ve kata kilidi **yok**. Amaç kullanımı artırmak/kolaylaştırmak; sayı istemek kaydı zorlaştırır, tecrübeli kişi katayı zaten çalışabilir. Kurallar yalnız **tavsiye** ve yalnız **30 günlük programa sıfırdan başlayanlar** için. Pratik kaydı, kata sayfaları ve kata kaydı olduğu gibi kalır.

İşler:
- [x] **B-33 Program içi tavsiyeler.** _✓ 2026-11-07 (dalda, deploy bekliyor)._ 30 günlük jo programında görünür tavsiye: "Her hareketi en az 10 tekrar çalış" ve "Önce temel vuruşlar: katalara programı bitirdikten sonra geç". Yerler: program açılış sayfası (kimin için olduğu), 1. gün, program bitiş ekranı ("Sırada katalar" → aiki-jo kata listesi linki). Zorunluluk, kilit, yeni alan, migration yok. Metin content-writer → fact-checker; uygulama developer → qa-reviewer. Puan 3×4/1.
- [x] **B-35 Konumlandırma metinleri.** _✓ 2026-11-07 program sayfası + landing hero; ✓ 2026-11-08 B-21 kampanya taslağı yeni çerçeveye uyarlandı (fact-checker: düzeltmeyle onay)._ Program açılış sayfası, landing hero alt metni ve B-21 kampanya taslağı "hocan yoksa buradan, temelden başla; topluluk yanında" çerçevesine; güvenlik notu korunur. B-33 ile aynı içerik turunda yapılabilir. Sorumlu: content-writer → fact-checker → developer. Puan 3×4/1.
- ~~B-34 Öğrenme yolu ve kata kilidi~~ — iptal (İlteriş 2026-11-06).
- Bağlantı: B-29 haftalık meydan okuma ve B-30 takip akışı "topluluk hocalığı" ayağı.
- [ ] **B-41 Her branş için 30 günlük program; kullanıcı istediğini seçer.** _İlteriş 2026-11-13, önce bokken._ `Program`/`ProgramDay` modeli zaten genel; kodda tek program sabit (`practice.py:152` `30-day-jo-suburi`). Yapılacaklar: (a) program listesi/seçimi: `/programs` dizini, dashboard ve rehberde branşa göre öneri, kullanıcı birden fazla programa başlayabilir mi kararı (varsayılan: aynı anda bir aktif program, istediği zaman değiştirir); (b) program başına içerik: content-writer → fact-checker, gün planı bizim pedagojik tasarımımız, teknik açıklamalar kaynaklı; B-33 kuralları (≥10 tekrar, önce temel) aynen. Sıra: **bokken** (aikiken suburi 1-7, `PROGRAMS["bokken"]` taslağından), sonra karate/taekwondo (GSC talebi), kendo, iaido, jodo. Partner gerektiren kata (kendo kata, kumitachi) tek başına programa konmaz. Sorumlu: content-writer → fact-checker → developer → qa-reviewer. _2026-12-01: B-41c kod `team/sprint-2026-12-01`'de (seed `30-day-taekwondo-kibon`, türetilmiş EN fact-checker onaylı, QA GEÇTİ); merge+deploy bekliyor. Sırada kendo/iaido/jodo içeriği._ _2026-11-30: B-41c taekwondo 30 gün içeriği TR onaylı (`content/verified/2026-11-30-30-gun-taekwondo-programi.md`); seed/kod merge sonrası._ _2026-11-27: B-41b kod `team/sprint-2026-11-27`'de (seed `30-day-karate-kihon`, EN fact-checker onaylı, QA GEÇTİ); merge+deploy+seed bekliyor. Sırada taekwondo içeriği._ _2026-11-25: B-41b karate 30 gün içeriği TR onaylı (`content/verified/2026-11-25-30-gun-karate-programi.md`); sırada seed + `/programs` listesi (kod)._ _Durum 2026-11-16: B-41a (bokken) kodu `team/sprint-2026-11-16`'da, QA GEÇTİ; sıradaki branş karate/taekwondo içeriği. 2026-11-18: suburi 1-7 EN metni onaylandı (`content/verified/2026-11-18-bokken-suburi-en.md`), seed uygulaması merge sonrası. 2026-11-19: TR+EN 1/2/4 ve suburi 7 başlığı yaması hazır (`patches/2026-11-19-b41a-2-tr-en.patch`), test ortamı yok.__

- [x] **B-41a-3 Bokken rehberi suburi metinleri.** _2026-11-21: fact-checker ONAY, QA GEÇTİ, `team/sprint-2026-11-21`'de; merge+deploy bekliyor._ _2026-11-20 QA bulgusu._ `app/guide_content.py` ~232-236: "Ichi no suburi" TR'de seed'den çıkarılan kaynaksız ifade ("Diz-kalça-omuz aynı anda düşer") duruyor; "Ni — Nana no suburi" başlığı §4 ("Shichi (nana)") ile uyumsuz; "savuşturma/deflection" ve "videoyla/öğretmenle öğrenilir" ifadeleri onaylı belge ve yeni konumlandırmayla çelişebilir. Akış: content-writer → fact-checker → developer. Küçük.

- [x] **B-42 Taikyoku Shodan yön hatası (canlı).** _2026-11-26: düzeltildi, QA geçti, merge+deploy bekliyor._ _Fact-checker 2026-11-25._ `app/guide_content.py` karate Taikyoku Shodan adımları 7-8. satır: 270°/180° sonrası yönler ters (batı↔doğu), TR+EN. Düzeltme taslağı `content/drafts/2026-11-25-taikyoku-shodan-yon-duzeltmesi.md`; aynı yerde gedan barai için "her katanın ilk hareketi" ifadesi de düzeltilecek. Akış: fact-checker (taslağı verified'e alır) → developer → qa-reviewer. Küçük, **sıradaki sprintte ilk iş**.

- [x] **B-43 Karate rehberi program özeti + dashboard program kartı.** _2026-11-27 developer bulgusu._ (a) `app/guide_content.py` `PROGRAMS["karate"]` eski metin onaylı programla çelişiyor ("1 dk hedef", "1-4. hafta Taikyoku"; onaylıda Taikyoku son hafta). Akış: content-writer → fact-checker → developer. (b) Dashboard'daki branşa göre program kartı `practice.py`'de jo'ya sabit; bokken/karate yok. Küçük kod işi. _2026-12-01: (a) yapıldı (`team/sprint-2026-12-01`, QA GEÇTİ). 2026-12-02: (b) yapıldı (`team/sprint-2026-12-02`, QA GEÇTİ). B-43 tamam._

- [ ] **B-44 Taegeuk 1 rehber metni denetimi.** _Fact-checker 2026-11-30._ `app/guide_content.py` taekwondo bölümündeki "18 hareket" kaynaklarda 16/18/20 olarak çelişkili; ayrıca rehberde blok adları (eolgul makki, momtong an makki) onaylı programla uyumlu mu bakılmalı. Akış: fact-checker → content-writer → developer. Küçük. _2026-12-03: metin onaylı (`content/verified/2026-12-03-b44-b45.md`, sayı yazılmaz); kod uygulaması merge sonrası (`guide_content.py:744`)._

- [ ] **B-45 Program sayfası genel tavsiye metni branşa uymuyor.** _Orkestratör 2026-12-01, 375px kontrolü._ `app/i18n/strings.py` `program_advice_basics_first` ("Önce temel vuruşlar: katalara programı bitirdikten sonra geç.") tüm programlarda ortak; taekwondoda "vuruş/kata" yerine poomsae, karatede "vuruş" uygun mu bakılmalı. Akış: content-writer → fact-checker → developer. Küçük. _2026-12-03: tek nötr metin onaylı, anahtar aynı; `program_day1_advice` da düzeltildi (`content/verified/2026-12-03-b44-b45.md`). Kod: `strings.py:315/317/851/853`, merge sonrası._

- [ ] **B-46 Program metinlerinde jo'ya özgü kalanlar + taekwondo sözlüğü notları.** _2026-12-04: içerik onaylı (`docs/team/content/verified/2026-12-04-b46.md`, 22 öğe); kod merge sonrası developer → qa-reviewer._ _Fact-checker 2026-12-03._ `strings.py:310-312`, `:846-848` (`program_finished`, `program_next_kata_link`, `program_for_whom`) tüm programlarda ortaksa jo'ya özgü; kullanım yeri kontrol edilmeli. Ayrıca `guide_content.py` taekwondo bölümünde kaynaksız/çelişkili notlar (:738, :746, :766, :779, :785-787, :794-796). Akış: content-writer → fact-checker → developer. Küçük.

Önerilen sıra: ~~B-42~~ (2026-11-26, merge+deploy bekliyor) → ~~B-41b kod~~ (2026-11-27, merge bekliyor) → **B-43** → ~~B-33~~ + ~~B-35~~ → ~~B-32~~ → ~~B-36~~ → **B-40 şablonu + B-37 ilk 5 sayfa (2026-11-13)** → B-41a bokken 30 gün içeriği (onaylı, 2026-11-15) → B-41a kod (2026-11-16, canlıda; İlteriş 2026-11-20) → ~~B-41a-2 seed bokken suburi metin uyumu~~ (2026-11-20, QA geçti, merge+deploy bekliyor) → ~~B-41a-3 bokken rehberi 7 suburi metni~~ (2026-11-21, QA geçti, merge bekliyor) → B-39 video adayları (1. tur 0/15 onay; 2. tur yalnız resmî kanallar) → B-37/B-39 sonraki partiler → B-28 → B-29/B-30.
