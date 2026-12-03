# Aktif Sprint — 2026-12-03

Dal: `team/sprint-2026-12-03` (`team/sprint-2026-12-02`'nin üstünden; zincirde merge edilmemiş 2 dal var: 12-01, 12-02). Push, deploy ve prod erişimi yok, `.env` okunmaz.
Plan: BACKLOG sırasına göre orkestratör seçti (PO agent'ı kullanım tasarrufu için çağrılmadı; sıra BACKLOG'da zaten "sırada B-44/B-45"). Bugün **yalnız içerik**: kod zinciri 3. dala uzamasın diye kod değişikliği yok, uygulama merge sonrasına.

## Hedef
Taekwondo/karate kullanıcısının program ve rehber sayfasında gördüğü metin, onaylı programlarla çelişmesin (güven). B-41b/B-41c programlarının `program_enroll` dönüşümünü destekleyen hijyen işi.

## İş 1 — B-44 Taegeuk 1 rehber metni (content-writer → fact-checker)
- `app/guide_content.py:742-744` Taegeuk 1 özeti: EN'deki "18 moves" kaynaklarda çelişkili; TR/EN uyumsuz. Sayı kesin kaynakla doğrulanamazsa sayı yazılmaz.
- Blok adları (arae makki, momtong an makki, eolgul makki) onaylı programla (`content/verified/2026-11-30-30-gun-taekwondo-programi.md`) uyumlu mu.
- Çıktı: onaylı TR+EN metin, `content/verified/2026-12-03-b44-b45.md`.

## İş 2 — B-45 `program_advice_basics_first` branşa uyum (content-writer → fact-checker)
- `app/i18n/strings.py:315` (EN), `:851` (TR); kullanım `app/templates/program_detail.html:20,69`. Ortak metin "vuruş/kata" diyor; taekwondoda poomsae, bokken/jo'da suburi. Ya tüm branşlara uyan tek nötr metin ya da branş başına metin (yeni anahtar) önerilir; B-33 ilkesi (önce temel, sonra kata/poomsae) korunur.
- Çıktı: aynı verified belgede TR+EN, developer için uygulama notu.

## Kapsam dışı
Kod uygulaması (merge sonrası developer → qa-reviewer). Belgede olmayan metin uydurulmaz.

## Sonuç
Fact-checker: **DÜZELTMEYLE ONAY** (B-45'te "ilk kata ya da poomsae"). Nihai metin `content/verified/2026-12-03-b44-b45.md`. Kod değişmedi, QA gerekmedi.
