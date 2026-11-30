# ANALISA — Defend Your Weirdest Food Combo in One Line

- Slug: `u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870`
- Tanggal: 1 Des 2026 ~00:40–01:00 WIB
- Pemenang (top-1): **F1** — 156 karakter
  > Avocado mashed with soy sauce and wasabi is poor man's toro: the creamy flesh turns silky, the salt sharpens it, and the wasabi sneaks up like a plot twist.

## 24 draf (6 premis x 4 sudut) — panjang dihitung python

| ID | Premis | Sudut | Karakter |
|----|--------|-------|----------|
| A1 | Watermelon + soy sauce | sensorik | 161 |
| A2 | Watermelon + soy sauce | ilmiah-amatir | 165 |
| A3 | Watermelon + soy sauce | memori | 145 |
| A4 | Watermelon + soy sauce | deadpan/juri | 136 |
| B1 | Kimchi + vanilla ice cream | sensorik | 153 |
| B2 | Kimchi + vanilla ice cream | ilmiah-amatir | 166 |
| B3 | Kimchi + vanilla ice cream | memori | 161 |
| B4 | Kimchi + vanilla ice cream | deadpan/juri | 143 |
| C1 | Durian + black coffee | sensorik | 165 |
| C2 | Durian + black coffee | ilmiah-amatir | 163 |
| C3 | Durian + black coffee | memori | 157 |
| C4 | Durian + black coffee | deadpan/juri | 147 |
| D1 | Banana + sambal | sensorik | 154 |
| D2 | Banana + sambal | ilmiah-amatir | 144 |
| D3 | Banana + sambal | memori | 145 |
| D4 | Banana + sambal | deadpan/juri | 149 |
| E1 | Sardines + strawberry jam | sensorik | 160 |
| E2 | Sardines + strawberry jam | ilmiah-amatir | 156 |
| E3 | Sardines + strawberry jam | memori | 151 |
| E4 | Sardines + strawberry jam | deadpan/juri | 150 |
| F1 | Avocado + soy sauce + wasabi | sensorik | 156 |
| F2 | Avocado + soy sauce + wasabi | ilmiah-amatir | 152 |
| F3 | Avocado + soy sauce + wasabi | memori | 142 |
| F4 | Avocado + soy sauce + wasabi | deadpan/juri | 148 |

Semua draf 136–166 karakter (target 120–180, gate 1–199). Daftar lengkap di `../candidates.txt`.
Larangan dipatuhi: tidak ada teks house yang ditiru (anchor/rung tidak ada di kit ini — baru di final kit), tidak ada contoh sponsor (pickles in milkshake, ketchup on scrambled eggs, cereal with orange juice), tidak ada combo meme (fries + ice cream, pizza + pineapple, peanut butter + pickles).

## Proxy judge (swap-order, 2 model gratis via Groq)

Model 1: `openai/gpt-oss-20b` (Groq). Model 2 (tie-break final): `qwen/qwen3.8-27b` (Groq).
Prompt judge = brief juri house verbatim urutan kriteria 1–5. Setiap pasangan dinilai 2x (A/B lalu B/A); menang hanya bila kedua arah sepakat pada entri yang sama. Catatan: `max_tokens` 200 gagal (kemakan reasoning) — dipakai 1200.

Shortlist awal (1 terbaik per premis, alasan tertulis):
- A1 — alasan sensorik paling vivid ("crunch turns to fireworks") + ajakan coba.
- B1 — kontras dingin-pedas paling padat, penutup "sweet, sour, spicy, gone".
- C2 — sudut "best lawyer" paling orisinal, alasan pahit-vs-lemak konkret.
- D4 — metafora negosiasi + wit di akhir, alamat ke juri.
- E4 — "the line I will die on" + personifikasi jam/roti, wit terkuat premis E.
- F1 — analogi "poor man's toro" + alasan tekstur konkret + twist wasabi.

Hasil turnamen:
- SF1 A1 vs B1 → A1 menang dua arah (margin 3, 3). Alasan: argumen sensorik lebih vivid + ajakan coba.
- SF2 C2 vs D4 → C2 menang dua arah (margin 3, 4). Alasan: detail sensorik + wit "best lawyer" lebih kuat.
- SF3 E4 vs F1 → F1 menang dua arah (margin 3, 4). Alasan: justifikasi rasa lebih jelas + twist "plot twist".
- Final-1 A1 vs C2 → A1 menang dua arah (margin 3, 2).
- Final A1 vs F1 (gpt-oss-20b) → SPLIT 1–1: A1 menang margin 4 saat jadi A, F1 menang margin 3 saat jadi A — bias posisi, tidak sepakat.
- Final ulang (qwen/qwen3.8-27b) → F1 menang dua arah (margin 2, 3). Alasan: analogi "poor man's toro" memberi jangkar kuliner konkret + wit "plot twist" lebih unggul dari imaji "fireworks" A1.
- Total game final A1 vs F1: F1 3 menang (margin 3, 2, 3) vs A1 1 menang (margin 4). **Pemenang: F1.**

## Kenapa F1 menang — per kriteria juri

1. **Membela combo aneh (kriteria 1):** menyebut ketiga bahan (avocado, soy sauce, wasabi) + alasan cocok (creamy/silky, garam mempertajam, wasabi memotong). Bukan daftar bahan — ada argumen.
2. **Persuasif (kriteria 2):** alasan sensorik konkret: daging creamy jadi silky, garam mempertajam lemak, wasabi memberi kejutan pedas. Analogi toro bikin pembaca langsung membayangkan rasa sushi mahal — mau coba.
3. **Wit (kriteria 3):** "sneaks up like a plot twist" di 5 kata terakhir — twist yang juga menjelaskan sensasi wasabi (datang belakangan, menyergap).
4. **Orisinalitas (kriteria 4):** combo alpukat + kecap + wasabi sebagai "poor man's toro" bukan meme, bukan contoh sponsor; sudut analogi kuliner (bukan sekadar "aneh tapi enak").
5. **Craft (kriteria 5):** satu kalimat padat 156 karakter (156 bytes, ASCII murni — untung tie-break byte), tiga beat jelas, tanpa kata mubazir.
