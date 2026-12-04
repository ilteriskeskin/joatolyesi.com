# Aktif Sprint — 2026-12-04

Dal: `team/sprint-2026-12-04` (`team/sprint-2026-12-03`'ün üstünden). Zincirde merge edilmemiş 3 dal var (12-01, 12-02, 12-03), bu yüzden bugün kod yok, yalnız içerik. Push, deploy ve prod erişimi yok.
Plan: Orkestratör BACKLOG sırasına göre seçti. Kullanım tasarrufu için PO çağrılmadı.

## İş — B-46 Program metni + taekwondo rehber notları (content-writer → fact-checker)
- `program_finished` (`strings.py:310/846`) tüm programlarda ortak ve "Sırada katalar" diyor. Taekwondo ve bokken programlarıyla çelişiyor. `program_for_whom` ve `program_next_kata_link` yalnız jo için kullanılıyor; değişiklik gerekmiyor.
- `guide_content.py` taekwondo bölümündeki kaynaksız ve çelişkili notlar.

## Sonuç
Fact-checker: **DÜZELTMEYLE ONAY.** 22 öğe: 12 onay, 10 düzeltmeyle onay, tümden red yok. Nihai metin: `docs/team/content/verified/2026-12-04-b46.md`. Kod değişmedi, QA gerekmedi.
