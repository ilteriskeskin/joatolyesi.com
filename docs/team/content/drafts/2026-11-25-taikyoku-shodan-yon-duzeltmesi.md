---
type: kata
target: app/guide_content.py#karate.kata["Taikyoku Shodan"].steps (satır 7-8, TR+EN)
discipline: karate
status: applied (2026-11-26)
---

# Taikyoku Shodan dökümü: yön düzeltmesi

Fact-checker B-41b denetiminde buldu (2026-11-25). Yalnız iki satırda yön değişiyor, başka değişiklik yok.

| Satır | Mevcut TR / EN | Doğru TR / EN |
|---|---|---|
| 7 | "270° dön (batı): gedan barai + oi tsuki" / "Turn 270° (west)…" | "270° dön (doğu): gedan barai + oi tsuki" / "Turn 270° (east): gedan barai + oi tsuki" |
| 8 | "180° (doğu): gedan barai + oi tsuki" / "180° (east)…" | "180° (batı): gedan barai + oi tsuki" / "180° (west): gedan barai + oi tsuki" |

Gerekçe: Başlangıç kuzeye bakar. Kuzey hattının sonunda (8. hareket, kiai) sola 270° dönülür ve doğuya bakılır (9. hareket). Ardından 180° dönülür ve batıya bakılır (11. hareket). Sonra sola 90° dönülerek güneye bakılır (13. hareket).[^sat] Mevcut metin kendi içinde de tutarsız, çünkü doğudan sola 90° dönen kuzeye bakar, güneye değil. Satır 1-6 ve 9-10, 20 hareket ve kiai 8/16 kaynaklarla uyumlu.[^sat][^ky][^nst]

[^sat]: Satori Dojo, "Understanding Kata Applications", https://satori-dojo.com/wp-content/resources/karate/Kata-Taikyoku-to-Machine-Gun.pdf, erişim 2026-11-25. Pusula yönleriyle 20 hareketlik döküm.
[^ky]: KarateYon, http://karateyon.blogspot.com/2010/11/taikyoku-shodan.html, erişim 2026-11-25. Göreli yönlerle 20 hareket.
[^nst]: Northstowe Karate, https://www.northstowekarate.com/kata/heian/, erişim 2026-11-25. Kiai 8/16, 270° dönüşler 9/17.

## Denetim — 2026-11-25
- Sonuç: ONAYLANDI (fact-checker'ın kendi düzeltmesi; developer doğrudan uygulayabilir). Bkz. verified/2026-11-25-30-gun-karate-programi.md bölüm 5.
