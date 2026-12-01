# SPEC — The Useless Invention Pitch Tank (v1 probe R1)

## Kandidat (semua lolos gate 1–200 karakter, dihitung kode)

| ID | Konsep | Karakter | Byte |
|----|--------|----------|------|
| A | SnoozeButton 3000 — alarm yang tombol snooze-nya men-snooze dirinya sendiri | 184 | 188 |
| B | LumaLamp — lampu yang hanya menyala di bawah sinar matahari langsung | 179 | 179 |
| C | EverDry Towel — handuk anti-air total sampai tak bisa disebut handuk | 174 | 174 |
| D | ChronoYesterday — jam dinding yang selalu menunjukkan waktu kemarin | 170 | 174 |
| E | QuietKettle — ketel yang merebus air secara diam-diam, tak terlihat, dan tidak sama sekali | 162 | 166 |

Teks lengkap tiap kandidat: lihat `candidates.txt` (disimpan bersama lane ini).

## Mock-judge (reasoning-based, kriteria brief urutan 1–5)

Skor kriteria 1–5 per kandidat (skala 1–5):

| ID | K1 | K2 | K3 | K4 | K5 | Total |
|----|----|----|----|----|----|-------|
| A | 5 | 4 | 5 | 4 | 3 | 21 |
| B | 5 | 4 | 5 | 5 | 4 | 23 |
| C | 5 | 5 | 5 | 4 | 4 | 23 |
| D | 5 | 5 | 4 | 5 | 4 | 23 |
| E | 5 | 4 | 4 | 4 | 5 | 22 |

Catatan eliminasi: B terdegradasi karena sudutnya dekat trope stock
"senter/lampu tenaga surya" (lampu yang hanya hidup di siang hari) — risiko
terbaca generik oleh juri. Final: C vs D.

## Final C vs D — 10 duel (urutan A/B bergantian, format house: pemenang
## per call = 0,5 + margin/10; game = mean 2 call berurutan)

| Duel | A | B | Pemenang | Margin | Alasan singkat |
|------|---|---|----------|--------|----------------|
| 1 | C | D | D | 2 | K2: "never wrong, just never on time" mendarat lebih cepat |
| 2 | D | C | C | 2 | K2: keruntuhan definisi C lebih clever di bawah joke |
| 3 | C | D | C | 3 | K3: rantai 3 langkah C vs 1 paradoks D yang diulang 2x |
| 4 | D | C | D | 2 | K4: D lebih tight, tutup di beat terkuat |
| 5 | C | D | D | 2 | Repeatability: line D paling gampang diulang investor |
| 6 | D | C | C | 1 | K2: C menang tipis di cleverness underneath |
| 7 | C | D | C | 2 | K3: follow-through C jelas lebih kuat |
| 8 | D | C | D | 3 | Repeatability: D bekerja di luar konteks |
| 9 | C | D | C | 1 | K2: nama "ChronoYesterday" sedikit punny |
| 10 | D | C | D | 2 | Freshness: paradoks jam-kemarin lebih orisinal dari trope handuk |

Game (mean 2 duel): G1 (1+2) 0,50–0,50 seri; G2 (3+4) C 0,55–0,45;
G3 (5+6) D 0,55–0,45; G4 (7+8) D 0,55–0,45; G5 (9+10) D 0,55–0,45.

**PEMENANG: D — ChronoYesterday. Skor game 3–1–1 (D–C–seri),
rata-rata game D 0,53 vs C 0,47. D juga lebih kecil (170 karakter vs 174).**

## Line final (D)

> Introducing the ChronoYesterday: a wall clock that always shows yesterday's time — perfectly accurate, twenty-four hours late — so you're never wrong, just never on time.

- 170 karakter, 174 byte, gate 1–200 OK.
- Tidak bertabrakan dengan judul field yang terlihat (doorbell / pet
  umbrella / socksort / toastminder / marine parallax / precise kernel /
  modest atlas).
- Kriteria: bernama (ChronoYesterday) + pekerjaan biasa (menunjukkan waktu)
  + gagal total (selalu 24 jam telat) + suara pitch investor + tutup di
  beat terkuat.
