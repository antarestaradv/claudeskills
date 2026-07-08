---
name: antarestar-live-schedule
description: >
  Generate jadwal live streaming Antarestar dalam bentuk HTML interaktif (papan absen + edit jadwal).
  Pakai skill ini setiap Faiz minta: "bikinin jadwal live bulan X", "jadwal host/co-host", "rolling
  marketplace", "atur shift live", "ploting toko live", atau ada perubahan cuti/izin/libur host yang
  perlu di-replot. Output: 1 file .html (buka di browser) berisi roster format Excel Antarestar
  (grid "M"), rolling marketplace 3-orang/shift, rekap plotting bulanan, mode Absen & mode Edit Jadwal.
---

# Antarestar Live Schedule Generator

Engine + generator jadwal live shopping Antarestar. Semua aturan operasional udah baked-in di
`scheduler.py`. Output utama = HTML interaktif (dari `generate.py` + `template.html`).

## Cara pakai (default)
```bash
python generate.py <tahun> <bulan>            # output ke /mnt/user-data/outputs/
python generate.py 2026 7                     # -> Jadwal_Live_Juli2026.html
python generate.py 2026 8 /path/output.html   # custom path
```
Lalu `present_files` file HTML-nya ke Faiz.

## Aturan operasional yang sudah baked-in
- **11 host + 4 co-host.** Tiap orang kerja 5 hari, libur 2 hari/minggu.
- **3 shift:** S1 09:00–17:00 · S2 17:00–00:00 · S3 00:30–08:30.
- **Rotasi MUNDUR mingguan (S1→S3→S2→S1)** untuk host & co-host → **gak pernah ada transisi S3→S1**
  (abis shift malam langsung pagi). Co-host juga **1 shift per minggu** (gak loncat harian).
- **Akun:** prioritas = Shopee Mall, TikTok Mall · kecil = Shopee Star, TikTok Store.id.
- **Rolling toko 1 shift = 3 orang:** Shopee Mall · TikTok Mall · (Shopee Star + TikTok Store.id digabung
  1 orang). Host ke-4 (kalau shift-nya 4 orang) = Backup Toko Mall. Max 2 akun/host.
- **Coverage:** S1 & S2 diusahain 3 orang; S3 nyesuain (2–3). Hard floor 2 (2 host tetap nutup 4 akun).
  Catatan kapasitas: 4 host × libur 2 hari = 8 hari-libur > 7 hari, jadi PASTI ada 1 hari/shift turun ke 2.
- **Aturan libur weekend** (sensitif, host komplain kalau salah), tergantung shift orangnya minggu itu:
  - SATRIA: S1→Min, S2→Sab, S3→Sab · GUNTUR: S1→Min, S2→Sab, S3→Sab
  - LULU: S1→Sab, S2→Min, S3→Jum · LAIKHA: S1→Min, S2→Sab, S3→Jum
  - Host lain: weekday fleksibel, engine balance otomatis.
- Seed shift dirancang biar SATRIA/GUNTUR/LAIKHA (aturan mirip) selalu kepisah shift → libur weekend gak numpuk.

## Fitur HTML output
- **Roster format Excel Antarestar**: header hari salmon + tanggal, nama dikelompokin warna per shift,
  grid sel berwarna, panel BREAK RULES, blok CO HOST cyan, baris Coverage.
- **Mode Absen** (default): klik sel → "M" (co-host absen masuk), klik lagi → hapus.
- **Mode Edit Jadwal**: klik shift lain → pindahin shift; klik shift aktif → jadiin libur. Auto-update semua.
- **Guardrail**: warning merah kalau ada transisi bahaya (S3→S1 / S2→S3); warning kuning kalau libur ≠ 2
  hari atau coverage < 2.
- **Rolling Marketplace**: semua host per shift + role store (editable).
- **Rekap Plotting Bulanan**: per host (hari terjadwal + berapa minggu pegang tiap store) & per store (total slot).
- Tombol: Reset Absen, Reset Jadwal (balik rotasi awal), Print/PDF.

## Kustomisasi (edit `scheduler.py` lalu re-run)
- Ganti **anggota** → `HOSTS`, `COHOSTS`.
- Tambah/ubah **akun** → `PRIORITY_ACCOUNTS`, `SMALL_ACCOUNTS` (+ sesuaikan `rolesFor` di `template.html`
  kalau jumlah akun/role berubah).
- Ubah **aturan libur weekend** → `WEEKEND_OFF`. Ubah **jam shift** → `BREAKS` di `template.html`.
- Ubah **seed shift dasar** → `default_state()['base_shift']`.

## Cuti / izin spesifik & lanjut rotasi (edit `generate.py`)
- Cuti minggu tertentu: isi dict `LEAVE = { week_index: {'NAMA': [hari_idx]} }` (Sen=0..Min=6, week_index 0-based).
- Lanjutin rotasi dari bulan sebelumnya biar adil: set `START_OFFSET = (week_offset terakhir bulan lalu + 1)`.

## Yang HARUS dicek tiap generate
1. **0 transisi S3→S1 / S2→S3** (host & co-host). 2. **Aturan libur weekend 4 host ke-respect.**
3. **Coverage** tiap shift ≥ 2 tiap hari. 4. Kalau cuti numpuk bikin coverage drop → lapor Faiz +
   kasih opsi (geser libur / co-host naik / akun kecil dimatiin), jangan dipaksa.

## File
- `scheduler.py` — engine (rotasi, libur, coverage, marketplace).
- `template.html` — UI interaktif (placeholder `__DATA_JSON__`, `__MONTH_LABEL__`).
- `generate.py` — orchestrator/CLI per bulan.
