# B-41c türetilmiş metin onayı (taekwondo 30 gün) — 2026-12-01, fact-checker

- Sonuç: ONAYLANDI
- Kaynak: `2026-11-30-30-gun-taekwondo-programi.md` (onaylı), karşılaştırma `2026-11-25-30-gun-karate-programi.md` ve `app/seed.py` karate şablonu.
- Onaylanan metinler (`git diff`, 2026-12-01):
  1. Başlık TR "30 Günlük Taekwondo Başlangıç Programı" = onaylı belgenin başlığı; EN "30-Day Taekwondo Beginner Program" anlam eşi. Slug `30-day-taekwondo-kibon` iç tanımlayıcı, kullanıcıya görünmüyor.
  2. EN gün şablonu (ısınma, set, "Log your session when done", tekrar günü) onaylı belgenin TR şablonu ve EN notuyla, karate EN kalıbıyla birebir; TR-EN eşliği tam.
  3. Gün 24-27 "Öneri / Suggested" cümleleri belgedeki "bölümü (24-25) / poomsae'yi (26-27) baştan sona en az 10 kez" kuralının aynısı; hareket sayısı yok.
  4. `strings.py` (guide_program_short_link_taekwondo, program_for_whom_taekwondo, program_next_kata_link_taekwondo) ve `program_detail.html`: bokken/karate kalıbının uyarlaması; kata sayfasında taekwondo poomsae + teknik içeriği var, link metni doğru.
- Kontrol: hareket sayısı, kuşak/derece, sağlık iddiası yok. Güvenlik uyarısı ("zorlama, hocana danış") onaylı metinle aynı. "10 tekrar" B-33 tavsiyesi olarak işaretli.
- Açık kalan (bu onayın dışında): kata sayfasındaki Taegeuk 1 "18 hareket" ifadesi hâlâ kaynaksız (bkz. 2026-11-30 denetim [10]).
