# CANDIDATES.md — Vibe Check (u-pucuys-vibe-check-d15fe71b)

Audit QC seleksi kandidat (K1). 11 kandidat, duel pairwise internal memakai
urutan kriteria juri: (1) vibe → (2) spesifisitas → (3) humor → (4) kebenaran →
(5) kesegaran. Panjang dihitung dengan Python (karakter Unicode, em-dash = 1).

## Pemenang

**#1 — C1 (140 karakter):**
> This repo held open auditions, ran pairwise duels, and scored ten one-liners on a 100-point rubric — all to hire one sentence chasing $1.18.

Alasan menang: satu-satunya kandidat dengan tiga fakta bernomor yang hanya repo
ini punya (10 kandidat, duel pairwise, rubrik 100 poin) + punchline ekonomi
($1.18). Semua klaim terverifikasi di repo: BRIEF.md §E, file ini, dan (setelah
build) main.py. Tidak satu pun dari 53 rival live yang memakai sudut
proses-seleksi-entry.

## Finalis

**#2 — C5 (130 karakter):**
> Dear judge: this repo wrote ten jokes, dueled them pairwise, and kept the one you are reading — please do not tell the other nine.
Alasan kalah tipis vs C1: 30 karakter dipakai menyapa juri, bukan menyebut vibe;
"Dear judge" berisiko terbaca sebagai rayuan. Sapaan juri memang diizinkan RULES,
tapi C1 lebih murni di kriteria 1–2.

**#3 — C9 (100 karakter):**
> A codebase that filed its birth certificate, then its license, and only then got around to the joke.
Alasan kalah vs C1: elegan dan terpendek di finalis (tie-break byte bagus), tapi
tanpa angka/rubrik — kalah spesifisitas; "the joke" lebih samar dari "one sentence
chasing $1.18".

## Eliminasi

| # | Kandidat | Panjang | Alasan eliminasi |
|---|---|---|---|
| C2 | Born with nothing but a birth certificate: its first commit is a drand receipt, its second a license, and the code showed up third. | 131 | Sudut drand sudah dipakai erin01 ("A drand anchor in every repo") — kalah kesegaran |
| C3 | Two commits of paperwork, one commit of code, and a README wearing three badges for a two-dollar bounty. | 104 | Badge generik (semua entry GitHub wajib 3 badge); premis lebih tipis dari C1 |
| C4 | One Python file whose entire job is printing a single sentence, after a hundred lines of brief explaining why that sentence. | 124 | "A hundred lines" tidak akurat; eskalasi lebih lemah dari C1 |
| C6 | A codebase that spent an hour of agent labor, ten candidates, and a hundred-point rubric chasing one dollar eighteen. | 117 | "An hour of agent labor" tidak terverifikasi di repo; sudut ekonomi lebih lemah di kriteria 1 |
| C7 | A repo where the brief is longer than the program, the candidates file longer than the brief, and the joke is one sentence. | 123 | Premis sama dengan C1 tanpa angka konkret; didominasi C1 di spesifisitas |
| C8 | One more repo in a farm of hundreds, each born the same morning with a birth certificate and a dream of $1.18. | 110 | Tentang workspace, bukan repo ini — kriteria kebenaran gagal untuk "codebase ini" |
| C10 | README first, badges first, license first — the code is the afterthought this repo keeps apologizing for. | 105 | "README/badges/license first" generik, berlaku untuk semua entry GitHub |
| C11 | The vibe is a job interview where ten jokes applied and one got hired. | 70 | C1 versi kompres — kalah duel vs C1 di spesifisitas; dicatat sebagai alternatif terpendek |

## Duel kunci (ringkas)

- C1 vs C5 → C1 (kemurnian vibe atas sapaan juri)
- C1 vs C9 → C1 (angka + rubrik atas elegi ringkas)
- C1 vs C2 → C1 (sudut drand sudah dipakai rival)
- C1 vs C7/C11 → C1 (versi lengkap atas versi kompres)
- C5 vs C9 → C5 (humor "the other nine" atas keringkasan)

QC internal entry pemenang: **93/100** (lihat BRIEF.md §F).
