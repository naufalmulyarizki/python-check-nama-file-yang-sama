![preview1](https://r2.fivemanage.com/WX5Hv6yMgODTgG2WF6rml/images/backgroundgithub.png)

# Deteksi Nama File Duplikat

Script Python untuk **mendeteksi file dengan nama yang sama (duplikat)** di dalam sebuah folder beserta sub-foldernya, lalu menyimpan hasilnya ke file `.txt`. Cocok untuk merapikan koleksi file seperti `.rbxm`/`.rbxl` yang sering terunduh berulang (misalnya `File (2).rbxm`, `File (3).rbxm`).

---

## Fitur

- Memindai folder (dan sub-folder) untuk mencari nama file yang sama.
- Mendukung banyak ekstensi sekaligus (default `.rbxm` dan `.rbxl`).
- Mengenali varian salinan bernomor: `File (2)`, `File (3)`, `- Copy`.
- Menyimpan hasil ke file `.txt`.
- Opsi memindahkan salinan duplikat ke folder lain (menyisakan 1 file per kelompok).
- Opsi mengecualikan folder tertentu dari pemindaian.
- Opsi mengabaikan perbedaan huruf besar/kecil.

---

## Persyaratan

- **Python 3.6+** (hanya memakai pustaka bawaan, tidak perlu instalasi tambahan).

---

## Cara Menjalankan

```powershell
python deteksi_nama_file.py [folder] [opsi]
```

Jika `folder` tidak diisi, script memindai folder tempat perintah dijalankan.

---

## Daftar Command / Opsi

| Opsi | Bentuk Panjang | Keterangan |
|------|----------------|------------|
| `folder` | — | Folder yang dipindai (default: folder saat ini). |
| `-o NAMA` | `--output NAMA` | Nama file `.txt` hasil (default: `hasil_duplikat.txt`). |
| `-n` | `--non-rekursif` | Hanya pindai folder utama, tanpa sub-folder. |
| `-i` | `--abaikan-huruf-besar` | Anggap `File.rbxm` sama dengan `file.rbxm`. |
| `-g` | `--gabung-nomor` | Anggap `File (2)`, `File (3)`, `File` sebagai nama yang sama. |
| `-p FOLDER` | `--pindah FOLDER` | Pindahkan salinan duplikat ke FOLDER (sisakan 1 per kelompok). |
| `-x FOLDER` | `--kecualikan FOLDER` | Folder yang tidak ikut dipindai (bisa diulang beberapa kali). |
| `-e EKST...` | `--ekstensi EKST...` | Ekstensi yang dipindai (default: `.rbxm .rbxl`). |
| `-h` | `--help` | Tampilkan bantuan. |

---

## Contoh Penggunaan

### 1. Deteksi dasar
Memindai folder Downloads dengan format default (`.rbxm` & `.rbxl`):
```powershell
python deteksi_nama_file.py "C:\Users\Naufal\Downloads"
```

### 2. Simpan hasil ke nama file lain
```powershell
python deteksi_nama_file.py "C:\Users\Naufal\Downloads" -o hasilku.txt
```

### 3. Hanya folder utama (tanpa sub-folder)
```powershell
python deteksi_nama_file.py "C:\Users\Naufal\Downloads" -n
```

### 4. Gabungkan varian bernomor
`File (2)`, `File (3)`, dan `File` dianggap sama:
```powershell
python deteksi_nama_file.py "C:\Users\Naufal\Downloads" -g
```

### 5. Pindahkan salinan duplikat
Menyisakan 1 file per kelompok, sisanya dipindah:
```powershell
python deteksi_nama_file.py "C:\Users\Naufal\Downloads" -g -p "C:\Users\Naufal\Downloads\FileSamaRbmx"
```

### 6. Kecualikan folder tertentu
```powershell
python deteksi_nama_file.py "C:\Users\Naufal\Downloads" -g -x "C:\Users\Naufal\Downloads\FileSamaRbmx"
```

### 7. Pilih format tertentu
```powershell
python deteksi_nama_file.py "C:\Users\Naufal\Downloads" -e .rbxm
```

### 8. Beberapa format sekaligus
```powershell
python deteksi_nama_file.py "C:\Users\Naufal\Downloads" -e .rbxm .rbxl .txt
```

### 9. Kombinasi lengkap
```powershell
python deteksi_nama_file.py "C:\Users\Naufal\Downloads" -g -e .rbxm .rbxl -x "C:\Users\Naufal\Downloads\FileSamaRbmx" -p "C:\Users\Naufal\Downloads\FileSamaRbmx" -o hasil.txt
```

### 10. Lihat bantuan
```powershell
python deteksi_nama_file.py -h
```

---

## Contoh Hasil (`hasil_duplikat.txt`)

```
Ditemukan 2 nama file .rbxm/.rbxl yang duplikat:

[WX Info panel.rbxm] -> 5 file:
    C:\Users\Naufal\Downloads\WX Info panel.rbxm
    C:\Users\Naufal\Downloads\WX Info panel (1).rbxm
    C:\Users\Naufal\Downloads\WX Info panel (2).rbxm
    C:\Users\Naufal\Downloads\WX Info panel (3).rbxm
    C:\Users\Naufal\Downloads\WX Info panel (4).rbxm

[Admin Panel.rbxm] -> 2 file:
    C:\Users\Naufal\Downloads\Admin Panel.rbxm
    C:\Users\Naufal\Downloads\New folder\Admin Panel.rbxm
```

---

## Catatan Penting

- Opsi `-p` **memindahkan file** (mengubah lokasi aslinya). Pastikan folder tujuan sudah benar sebelum menjalankan.
- Bila folder tujuan `-p` berada **di dalam** folder yang dipindai, tambahkan juga `-x` ke folder tujuan agar file yang sudah dipindah tidak terhitung ulang sebagai duplikat.
- Opsi `-e` menerima ekstensi dengan atau tanpa titik (`rbxm` maupun `.rbxm` sama-sama diterima) dan tidak sensitif huruf besar/kecil.
- Saat memindahkan, jika ada nama yang sama di folder tujuan, file otomatis diberi akhiran `(1)`, `(2)`, dst. agar tidak menimpa.
