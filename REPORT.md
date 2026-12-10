# REPORT — moon-review-earth-v1

- Slug: u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e
- Bounty: One Line: The Moon's Review of Earth ($2 pot, top 3, FREE)
- Deadline entri: 12:45 WIB 12 Des 2026. R1 cutoff 04:47 WIB 11 Des 2026.
- Repo: karmilanerila/moon-review-earth-v1

## Angle (V1, keluarga mekanisme: spesies-menatap-balik + penamaan + suvenir)

> One species started staring back at my craters; then it named me 'Moon' and put me on every postcard. (101 karakter)

Suara Bulan orang pertama; observasi konkret khas Bulan (spesies menatap
balik ke kawah); mekanisme mengejutkan: spesies itu menamai Bulan lalu
menjadikannya suvenir kartu pos — beat kedua dari "menatap balik" ke
"dipajang di kartu pos". Wit + emotional sting ringan (dijadikan objek
wisata). Quotable, bukan puisi generik, bukan label kategori.

## Best-of-15 pool (advisor = pool saja, bukan entri langsung)

Sumber per kandidat (model + status panggilan):
- CrowLLM minimax-m3.1-flash:free — C1, C2 (panggilan OK).
- CrowLLM qwen3.8-flash-next:free — GAGAL 503 "No provider is serving
  qwen3.8-flash-next:free" (10 Des 13:01 WIB); tidak menyumbang kandidat.
- OpenRouter recursive/flint-v1.1:free — O1 (panggilan habis di reasoning,
  1 kandidat usable dari reasoning trace; content null).
- Hcnsec glm-5.3-flash — H1, H2, H3 (panggilan habis di reasoning, 3
  kandidat usable dari reasoning trace; content null).
- Builder — B1–B9 (9 kandidat authored sendiri).

15 kandidat, semua ≤140 karakter (dicek via script, lihat /tmp/moon_pool.txt).
Strict Judge (hook 5 kata pertama, observasi konkret, wit/sting, quotable,
anti-klise, beat kedua): top-5 = C1, O1, H1, B5, B8. Pairwise internal:
C1 menang vs O1 (adegan + 3 detail konkret vs 1 reframe), vs H1 (mekanisme
khas Bulan vs lelucon Senin generik), vs B5 (postcard lebih segar dari
trope flag/footprint Apollo), vs B8 (wit + mekanisme vs sting melankolis).

## Pairwise vs top-3 pemenang comp tertutup sekeluarga (ALAT STUDI, bukan gate)

Pemenang pembanding (winner-patterns, skor final live): tooth fairy
820900 (one-funny-line #1), Afterbell 780861 (pitch-tank #1), eleven meows
772586 (housecat #1).
- C1 vs Afterbell (780861): KALAH — Afterbell punya mekanisme + beat
  kedua lebih ketat ("All the peace, a little guilt"); beat kedua C1
  (kartu pos) lebih lembut.
- C1 vs eleven meows (772586): KALAH — meows punya rantai mekanisme
  lebih padat (headphone makan meow, kedua belas di kopi, ke keyboard);
  C1 satu mekanisme.
- C1 vs tooth fairy (820900): KALAH — tooth fairy rantai 3-beat +
  konsekuensi (tidur mulut tertutup seminggu); C1 satu beat.
Verdict: C1 angle terkuat di pool kita, tapi di bawah pemenang 770k+ pada
kepadatan mekanisme — sesuai ekspektasi; V1 tetap dikirim sebagai tiket
keluarga mekanisme ini (V2/V3 nanti = keluarga mekanisme lain).

## Local check

- Determinisme 2x: byte-identik (cmp OK, 3 run terpisah).
- Zero-defect: 101 karakter UTF-8, 1 baris, bukan whitespace, mode 0644,
  tulis open("wb"), hormati MAKEFUN_OUTPUT_DIR, tanpa tempfile.
- main.py fresh di sesi ini, direvisi 3 edit turn terpisah (guard panjang +
  docstring).
- README: 3 badge live make.fun + footer ?ref=h379tqrk. LICENSE MIT + SPDX.
- About: homepage https://make.fun/c/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e
  + topic makefun (verifikasi via gh repo view).

## Status

Build + local check + commit + push + verifikasi About/README selesai.
STOP sebelum bundle/submit — koordinator re-bundle + submit.
