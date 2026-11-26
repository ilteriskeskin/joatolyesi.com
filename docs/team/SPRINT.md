# Aktif Sprint — 2026-11-26

Dal: `team/sprint-2026-11-26` (`team/sprint-2026-11-25` üstünden zincirlendi; o dal henüz merge edilmedi). Push, deploy ve prod erişimi yok, `.env` okunmaz.
Planı orkestratör yazdı (kullanım tasarrufu).

## İş 1: B-42 — Taikyoku Shodan yön hatası (canlı) — developer → qa-reviewer
Rehberde 7-8. adım yönleri ters (batı↔doğu, TR+EN); gedan barai için "her katanın ilk hareketi" aşırı genelleme. Düzeltme fact-checker tarafından 2026-11-25'te onaylandı.
Hipotez: yanlış yön tarifi yeni başlayanın katayı yanlış ezberlemesine yol açar; güvenilirlik büyümenin önkoşulu. Ölçüt: yok (doğruluk düzeltmesi).

## Sonuç
`app/guide_content.py` 5 satır düzeltildi. Testler 47 geçti / 127 atlandı. QA: GEÇTİ (yön dizisi kuzey → batı → doğu → kuzey → doğu → batı → güney → batı tutarlı).
