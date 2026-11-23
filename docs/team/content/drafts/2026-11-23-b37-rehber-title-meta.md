---
type: guide
target: rehber şablonu title/meta (guide_detail) — bokken, kendo, taekwondo
discipline: bokken, kendo, taekwondo
status: draft
---

# B-37: Rehber sayfaları için SEO title + meta (TR/EN)

Sprint 2026-11-23. Karakter sayıları python len() ile sayıldı (boşluk dahil, " | Joryu" dahil). Title ≤60, meta 120-155.
Kaynak tek yer: `app/guide_content.py` (sayfanın kendi içeriği). Dış kaynak gerekmedi; yeni teknik iddia eklenmedi.

SEO haritasındaki (2026-11-04) üç önerinin düzeltmesi: harita bazı vaatleri sayfada olmayan içeriğe dayandırıyordu. Aşağıdaki metinler bunlardan arındırıldı (bkz. "Haritadan sapmalar").

---

## 1. /guide/bokken

**Hedef sorgu:** bokken nedir, bokken suburi, bokken nasıl kullanılır (EN: bokken suburi, how to practice with bokken)

| Alan | Metin | Karakter |
|---|---|---|
| TR title | Bokken Suburi Nasıl Çalışılır? 12 Haftalık Program \| Joryu | 58 |
| TR meta | Bokken nedir, suburi nasıl çalışılır? Aiki-ken'in 7 suburisi, 5 kamae'si ve happo giri; tek başına çalışanlar için ilk 12 haftalık program. | 139 |
| EN title | Bokken Suburi: 7 Suburi, Kamae, 12-Week Plan \| Joryu | 52 |
| EN meta | How to start with a bokken: aiki-ken's 7 suburi, five kamae and happo giri, plus a 12-week plan for solo practice. Grip tips included. | 134 |

**Dayanak** (`GUIDE["bokken"]` ve `PROGRAMS["bokken"]`):
- "bokken nedir" / "tahta kılıç": `intro.tr` ("bokken (tahta kılıç)", aiki-ken = aikidonun bokken çalışması).
- "7 suburi", "happo giri": `intro.tr`/`intro.en` ("Iwama sisteminde 7 suburi, happo giri ve 5 kumitachi"); `techniques` grubu "7 Suburi"; `kata[0]` Happo giri.
- "5 kamae": `techniques` grubu "Kamae (duruşlar)" = 5 madde (Seigan/Chudan, Jodan, Hasso, Waki, Gedan); `PROGRAMS["bokken"]` son satır "5 duruş".
- "12 haftalık program": `PROGRAMS["bokken"]` (1-4, 5-8, 9-12. hafta). EN'de de var.
- "Grip tips" (EN): `intro.en` "Grip (te-no-uchi) is the foundation"; TR intro'da tutuş ayrıntısı.

---

## 2. /guide/kendo

**Hedef sorgu:** kendo nedir, kendo kata, nihon kendo kata (EN: nihon kendo kata, kendo basics suburi)

| Alan | Metin | Karakter |
|---|---|---|
| TR title | Kendo Suburi ve Nihon Kendo Kata Rehberi \| Joryu | 48 |
| TR meta | Kendo nedir? Tek başına çalışılan suburi, ashi sabaki ve kirikaeshi ile Nihon Kendo Kata özetleri; günlük 100 suburilik başlangıç programı. | 139 |
| EN title | Kendo Suburi and Nihon Kendo Kata Guide \| Joryu | 47 |
| EN meta | What is kendo? Solo suburi, footwork and kirikaeshi, short summaries of the Nihon Kendo Kata and a daily routine of 100 suburi. | 127 |

**Dayanak** (`GUIDE["kendo"]`, `PROGRAMS["kendo"]`):
- "Kendo nedir": `intro.tr` ilk cümle ("modern kılıç sporu ve yoludur"); EN intro "the modern way of the sword".
- suburi, ashi sabaki: `intro.tr`; `techniques` grupları "Suburi" ve "Ashi sabaki (ayak çalışması)".
- kirikaeshi: `techniques` grubu "Kirikaeshi"; `PROGRAMS["kendo"]` 4. satır.
- "Nihon Kendo Kata özetleri": `kata` listesi (Kata 1 Ipponme, 2 Nihonme, 3 Sanbonme, 4-7, Kodachi 1-3), her birinin `summary` alanı.
- "günlük 100 suburi": `intro.tr` ve `PROGRAMS["kendo"]` 2. satır ("100 suburi: 30 joge, 30 shomen, 20 sayu men, 20 haya suburi"; 30+30+20+20 = 100). EN program satırında da aynı.

---

## 3. /guide/taekwondo

**Hedef sorgu:** taegeuk poomsae sırası, taekwondo poomsae listesi (EN: taegeuk poomsae list, taekwondo forms)

| Alan | Metin | Karakter |
|---|---|---|
| TR title | Taegeuk Poomsae Sırası: Taegeuk 1-8 Rehberi \| Joryu | 51 |
| TR meta | Taegeuk 1'den 8'e poomsae sırası: her formun öne çıkan teknikleri, tekme ve duruş sözlüğü, tek başına çalışmak için günlük program. | 131 |
| EN title | Taegeuk Poomsae List: Taegeuk 1-8 Guide \| Joryu | 47 |
| EN meta | The WT colour-belt poomsae in order, Taegeuk 1-8: key techniques of each form, kicks and stances, and a daily solo practice plan. | 129 |

**Dayanak** (`GUIDE["taekwondo"]`, `PROGRAMS["taekwondo"]`):
- "Taegeuk 1-8": `intro.tr` ("renk kuşakları Taegeuk 1-8'i çalışır"), `intro.en` ("WT colour-belt set is Taegeuk 1-8"); `kata` ilk 8 madde sırayla (Il Jang ... Pal Jang).
- "her formun öne çıkan teknikleri": her Taegeuk maddesinin `summary` alanı (arae makki, olgul, sonnal, yop chagi, me jumeok, dollyo chagi, juchum seogi, dubal dangsong vb.).
- "tekme ve duruş sözlüğü": `techniques` grupları "Chagi (tekmeler)" ve "Seogi (duruşlar)" (ayrıca makki ve jireugi/chigi grupları var).
- "günlük program": `PROGRAMS["taekwondo"]` ("Her gün: ..." satırları; 1-6. hafta Taegeuk 1, sonrası ...).

---

## Haritadan sapmalar (neden öneriler birebir alınmadı)

- **Taegeuk önerisi** ("Taegeuk 1-8, Koryo ve devamı: poomsae isimleri, temsil ettikleri öğeler ..."): "temsil ettikleri öğeler" sayfada YOK (sayfa Taegeuk'ların sembolizmini anlatmıyor) → yazılmadı. "Koryo ve devamı" sayfada yalnız tek bir madde ("Koryo ve ötesi", 1. dan+, Koryo/Keumgang/Taebaek adları) olarak var; ayrı içerik yok, başlık/meta'da öne çıkarmak vaadi şişirirdi → meta'ya konmadı. Harita title'ındaki "Siyah Kuşak" ibaresi de aynı nedenle çıkarıldı.
- **Kendo önerisi** ("7 tachi + 3 kodachi formu", "men, kote, do, tsuki"): "7 tachi" sayısı sayfada açıkça yazmıyor (Kata 1, 2, 3 ve "Kata 4-7" maddelerinden türetilebilir ama doğrudan iddia değil) → sayı kullanılmadı. Men/kote/do/tsuki sayfada "Datotsu" grubunda var ama sorguya (kendo nedir / kata) daha az hizmet ettiği için meta'ya sığdırılmadı.
- **Bokken önerisi** ("ichi no suburi, kamae çeşitleri, ilk 12 hafta"): sayfa ile uyumlu; "ichi no suburi" yerine daha geniş arama niyetini (bokken suburi nasıl çalışılır) karşılayan ifade seçildi, 12 hafta ve kamae korundu.
- Title sonu hepsinde " | Joryu" (8 karakter, boşluklar dahil).

## Fact-checker için kontrol noktaları

1. **Bokken, "7 suburi":** sayfa bunu "Iwama sisteminde" diye atfediyor; meta'da "Aiki-ken'in 7 suburisi" yazıldı, Iwama kaydı düştü. Aiki-ken'in genel olarak 7 suburi olduğu doğru mu, yoksa "Iwama sisteminde" kaydı meta'da da gerekli mi? (Gerekliyse meta'ya "Iwama" eklenir; karakter payı var.)
2. **Bokken, "5 kamae":** sayfadaki beş madde (Seigan/Chudan, Jodan, Hasso, Waki, Gedan) aiki-ken'in standart beş duruşu mu, yoksa çizgiye göre değişir mi? Sayı doğrudan sayfadan; dış doğrulama istenir.
3. **Bokken "tahta kılıç" ve aiki-ken = aikidonun bokken çalışması:** tanım düzeyinde, sayfa cümlesine uygun; yine de kontrol.
4. **Kendo, "Nihon Kendo Kata":** sayfada kata maddeleri (1-3, 4-7, kodachi 1-3) var; meta yalnız "Nihon Kendo Kata özetleri" diyor, sayı vermiyor. Sayfa kata özetlerinin kendisi ayrı denetim konusu, bu görevin kapsamı dışı.
5. **Kendo, "100 suburi":** 30+30+20+20 = 100, sayfa ile birebir. "Joge suburi"nin kendoda standart ad olup olmadığı sayfa içeriği olarak zaten mevcut, bu görevde değiştirilmedi.
6. **Taekwondo, "WT colour-belt poomsae = Taegeuk 1-8" (EN meta):** sayfa intro.en ile aynı. TR intro'da "Kukkiwon (WT)" yazıyor; Kukkiwon ve WT'nin aynı sistem olarak anılması doğru mu (WT poomsae'leri WT tarafından, Kukkiwon müfredatı Kukkiwon tarafından yayımlanır)? Meta'da "WT" kullanıldı; gerekirse "Kukkiwon" ya da kurum adı hiç anılmadan yumuşatılır.
7. **Taegeuk 1-8 sırası ve "renk kuşağı" ifadesi:** sayfa tüm sekizini renk kuşağı olarak etiketliyor; meta "colour-belt" diyor. (Taegeuk 8'in "siyah kuşak sınavının katası" notu sayfada var ve çelişkili görünebilir: renk kuşağı seti vs. siyah kuşak sınavı. Bu sayfa içeriği meta'ya yansıtılmadı ama içerik denetiminde bakılmalı.)
8. **Taekwondo "günlük program":** program tasarımı Joryu'ya ait (PROGRAMS üst yorumu: pedagojik öneri), teknik iddia değil; meta'da "program" olarak sunuldu, yeni sayı yok.
9. **Genel (teknik SEO):** Title/meta, `?lang=` ile aynı URL'de dile göre değişecekse EN title/meta'nın yalnızca EN görünümde mi yoksa her ikisinde mi kullanılacağı developer/growth kararı (harita §0 yapısal not); bu taslak yalnız metin sağlıyor.
10. **Karakter sayıları:** Tüm title 47-58, tüm meta 127-139; kodda render edilirken HTML escape (kesme işareti) ve Jinja çıktısı sonrası uzunluk tekrar sayılmalı.
