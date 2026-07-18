#!/usr/bin/env python3
"""Deteksi nama file .rbxm/.rbxl yang sama (duplikat) di dalam sebuah folder.

Script akan memindai folder (dan sub-folder jika diinginkan) lalu
mengelompokkan file .rbxm/.rbxl berdasarkan nama. File dengan nama sama tetapi
berada di lokasi berbeda akan dilaporkan sebagai duplikat, lalu hasilnya
disimpan ke sebuah file txt.
"""

import argparse
import os
import re
import shutil
from collections import defaultdict

EKSTENSI = (".rbxm", ".rbxl")

# Cocokkan akhiran salinan seperti " (2)", "(3)", "- Copy", " (copy)" di akhir nama dasar
POLA_NOMOR = re.compile(r"\s*(?:\(\d+\)|-?\s*copy(?:\s*\(\d+\))?)\s*$", re.IGNORECASE)


def normalisasi_nama(nama, abaikan_nomor):
    """Kembalikan nama file yang dinormalisasi.

    Jika abaikan_nomor True, akhiran salinan seperti ' (2)', ' (3)', ' - Copy'
    dihapus sehingga 'File (2).rbxm' dan 'File.rbxm' dianggap sama.
    """
    if not abaikan_nomor:
        return nama
    dasar, ext = os.path.splitext(nama)
    dasar = POLA_NOMOR.sub("", dasar)
    return dasar + ext


def cari_nama_duplikat(folder, rekursif=True, abaikan_huruf_besar=False,
                       kecualikan=None, abaikan_nomor=False, ekstensi=EKSTENSI):
    """Kembalikan dict {nama_file: [daftar path]} untuk nama file yang muncul >1 kali."""
    kelompok = defaultdict(list)
    # kecualikan bisa berupa string tunggal atau daftar folder yang tidak ikut dipindai
    if kecualikan is None:
        daftar_kecuali = set()
    elif isinstance(kecualikan, str):
        daftar_kecuali = {os.path.abspath(kecualikan)}
    else:
        daftar_kecuali = {os.path.abspath(k) for k in kecualikan if k}

    def proses(nama, path):
        if not nama.lower().endswith(ekstensi):
            return
        kunci = normalisasi_nama(nama, abaikan_nomor)
        if abaikan_huruf_besar:
            kunci = kunci.lower()
        kelompok[kunci].append(path)

    if rekursif:
        for akar, dirs, files in os.walk(folder):
            # Jangan pindai folder yang dikecualikan (mis. folder tujuan pemindahan)
            if daftar_kecuali:
                dirs[:] = [d for d in dirs
                           if os.path.abspath(os.path.join(akar, d)) not in daftar_kecuali]
            for nama in files:
                proses(nama, os.path.join(akar, nama))
    else:
        for nama in os.listdir(folder):
            path = os.path.join(folder, nama)
            if os.path.isfile(path):
                proses(nama, path)

    # Hanya ambil yang muncul lebih dari sekali
    return {nama: paths for nama, paths in kelompok.items() if len(paths) > 1}


def pindahkan_duplikat(duplikat, tujuan, sisakan_satu=True):
    """Pindahkan file salinan dari tiap kelompok duplikat ke folder tujuan.

    Jika sisakan_satu True (default), satu file per kelompok tetap ditinggal
    dan sisanya dipindah. Jika False, hanya satu file per kelompok yang dipindah.

    Mengembalikan daftar tuple (asal, tujuan) untuk file yang berhasil dipindah.
    """
    os.makedirs(tujuan, exist_ok=True)
    dipindah = []

    for _, paths in sorted(duplikat.items()):
        # Tentukan file mana yang dipindah
        if sisakan_satu:
            akan_dipindah = paths[1:]  # sisakan file pertama, pindah sisanya
        else:
            akan_dipindah = paths[:1]  # pindah satu saja

        for asal in akan_dipindah:
            if not os.path.exists(asal):
                continue

            nama = os.path.basename(asal)
            target = os.path.join(tujuan, nama)

            # Hindari menimpa file yang sudah ada di tujuan
            if os.path.exists(target):
                dasar, ext = os.path.splitext(nama)
                counter = 1
                while os.path.exists(target):
                    target = os.path.join(tujuan, f"{dasar} ({counter}){ext}")
                    counter += 1

            shutil.move(asal, target)
            dipindah.append((asal, target))

    return dipindah


def tulis_hasil(duplikat, output_path):
    """Tulis hasil deteksi duplikat ke file txt."""
    with open(output_path, "w", encoding="utf-8") as f:
        if not duplikat:
            f.write("Tidak ditemukan nama file .rbxm/.rbxl yang duplikat.\n")
            return

        f.write(f"Ditemukan {len(duplikat)} nama file .rbxm/.rbxl yang duplikat:\n\n")
        for nama, paths in sorted(duplikat.items()):
            f.write(f"[{nama}] -> {len(paths)} file:\n")
            for p in paths:
                f.write(f"    {p}\n")
            f.write("\n")


def main():
    parser = argparse.ArgumentParser(
        description="Deteksi nama file .rbxm/.rbxl yang sama (duplikat) dalam sebuah folder."
    )
    parser.add_argument(
        "folder",
        nargs="?",
        default=".",
        help="Folder yang akan dipindai (default: folder saat ini).",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="hasil_duplikat.txt",
        help="Nama file txt untuk menyimpan hasil (default: hasil_duplikat.txt).",
    )
    parser.add_argument(
        "-n",
        "--non-rekursif",
        action="store_true",
        help="Hanya pindai folder utama, tanpa sub-folder.",
    )
    parser.add_argument(
        "-i",
        "--abaikan-huruf-besar",
        action="store_true",
        help="Anggap 'File.rbxm' dan 'file.rbxm' sebagai nama yang sama.",
    )
    parser.add_argument(
        "-g",
        "--gabung-nomor",
        action="store_true",
        help="Anggap 'File (2).rbxm', 'File (3).rbxm', 'File.rbxm' sebagai nama yang sama.",
    )
    parser.add_argument(
        "-p",
        "--pindah",
        metavar="FOLDER_TUJUAN",
        help="Pindahkan salah satu dari tiap file duplikat ke FOLDER_TUJUAN.",
    )
    parser.add_argument(
        "-x",
        "--kecualikan",
        action="append",
        default=[],
        metavar="FOLDER",
        help="Folder yang tidak ikut dipindai (bisa diulang beberapa kali).",
    )
    parser.add_argument(
        "-e",
        "--ekstensi",
        nargs="+",
        default=list(EKSTENSI),
        metavar="EKST",
        help="Ekstensi file yang dipindai (default: .rbxm .rbxl). Contoh: -e .rbxm .rbxl .txt",
    )
    args = parser.parse_args()

    if not os.path.isdir(args.folder):
        print(f"Error: '{args.folder}' bukan folder yang valid.")
        return

    # Normalisasi ekstensi: pastikan diawali titik dan huruf kecil
    ekstensi = tuple(
        (e if e.startswith(".") else "." + e).lower() for e in args.ekstensi
    )

    # Folder tujuan pemindahan selalu dikecualikan agar tidak terhitung ulang
    daftar_kecuali = list(args.kecualikan)
    if args.pindah:
        daftar_kecuali.append(args.pindah)

    duplikat = cari_nama_duplikat(
        args.folder,
        rekursif=not args.non_rekursif,
        abaikan_huruf_besar=args.abaikan_huruf_besar,
        kecualikan=daftar_kecuali,
        abaikan_nomor=args.gabung_nomor,
        ekstensi=ekstensi,
    )

    tulis_hasil(duplikat, args.output)

    if not duplikat:
        print("Tidak ditemukan nama file .rbxm/.rbxl yang duplikat.")
        print(f"Hasil disimpan ke: {os.path.abspath(args.output)}")
        return

    print(f"Ditemukan {len(duplikat)} nama file .rbxm/.rbxl yang duplikat.")
    print(f"Hasil disimpan ke: {os.path.abspath(args.output)}")

    if args.pindah:
        dipindah = pindahkan_duplikat(duplikat, args.pindah)
        print(f"Memindahkan {len(dipindah)} file ke: {os.path.abspath(args.pindah)}")


if __name__ == "__main__":
    main()
