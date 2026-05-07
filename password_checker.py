# ============================================
# PASSWORD STRENGTH CHECKER
# Cybersecurity Mini Project
# By: Gema Rajab Fauzan
# ============================================

import re
import string
import math

def cek_panjang(password):
    panjang = len(password)
    if panjang < 6:
        return 0, "Terlalu pendek (minimal 6 karakter)"
    elif panjang < 8:
        return 1, f"Pendek ({panjang} karakter)"
    elif panjang < 12:
        return 2, f"Cukup ({panjang} karakter)"
    else:
        return 3, f"Panjang ({panjang} karakter) ✓"

def cek_kompleksitas(password):
    skor = 0
    detail = []

    if re.search(r'[a-z]', password):
        skor += 1
        detail.append("Huruf kecil ✓")
    else:
        detail.append("Huruf kecil ✗")

    if re.search(r'[A-Z]', password):
        skor += 1
        detail.append("Huruf besar ✓")
    else:
        detail.append("Huruf besar ✗")

    if re.search(r'[0-9]', password):
        skor += 1
        detail.append("Angka ✓")
    else:
        detail.append("Angka ✗")

    if re.search(r'[!@#$%^&*()_+\-=\[\]{}|;:,.<>?]', password):
        skor += 1
        detail.append("Karakter spesial ✓")
    else:
        detail.append("Karakter spesial ✗")

    return skor, detail

def cek_pola_umum(password):
    # Password yang sering dipakai orang
    password_lemah = [
        'password', '123456', 'qwerty', 'abc123',
        'password123', 'admin', 'letmein', 'welcome',
        '12345678', 'monkey', 'dragon', 'master'
    ]

    if password.lower() in password_lemah:
        return True, "Password ada di daftar password paling umum!"

    # Cek urutan berulang
    if re.search(r'(.)\1{2,}', password):
        return True, "Password mengandung karakter berulang (aaa, 111, dll)"

    # Cek urutan keyboard
    urutan = ['qwerty', 'asdfgh', 'zxcvbn', '123456', 'abcdef']
    for u in urutan:
        if u in password.lower():
            return True, f"Password mengandung urutan keyboard '{u}'"

    return False, "Tidak ada pola umum yang berbahaya ✓"

def estimasi_crack_time(password):
    """Estimasi waktu brute force attack"""
    charset = 0
    if re.search(r'[a-z]', password): charset += 26
    if re.search(r'[A-Z]', password): charset += 26
    if re.search(r'[0-9]', password): charset += 10
    if re.search(r'[^a-zA-Z0-9]', password): charset += 32

    # Asumsi attacker bisa coba 1 miliar kombinasi per detik
    kombinasi = charset ** len(password)
    detik = kombinasi / 1_000_000_000

    if detik < 1:
        return "Kurang dari 1 detik"
    elif detik < 60:
        return f"{detik:.1f} detik"
    elif detik < 3600:
        return f"{detik/60:.1f} menit"
    elif detik < 86400:
        return f"{detik/3600:.1f} jam"
    elif detik < 31536000:
        return f"{detik/86400:.1f} hari"
    elif detik < 31536000000:
        return f"{detik/31536000:.1f} tahun"
    else:
        return f"{detik/31536000:.2e} tahun"

def analisis_password(password):
    print("\n" + "=" * 50)
    print(f"Analisis Password: {'*' * len(password)}")
    print("=" * 50)

    # 1. Cek panjang
    skor_panjang, info_panjang = cek_panjang(password)
    print(f"\nPanjang     : {info_panjang}")

    # 2. Cek kompleksitas
    skor_kompleks, detail_kompleks = cek_kompleksitas(password)
    print(f"\nKompleksitas:")
    for d in detail_kompleks:
        print(f"  - {d}")

    # 3. Cek pola berbahaya
    ada_pola, info_pola = cek_pola_umum(password)
    print(f"\nPola Umum   : {info_pola}")

    # 4. Estimasi crack time
    crack_time = estimasi_crack_time(password)
    print(f"\nEstimasi waktu di-crack: {crack_time}")

    # 5. Hitung skor total
    skor_total = skor_panjang + skor_kompleks
    if ada_pola:
        skor_total = max(0, skor_total - 3)

    # 6. Tentukan level
    print(f"\nSkor Total  : {skor_total}/7")
    if skor_total <= 1:
        level = "SANGAT LEMAH"
        saran = "Ganti password segera!"
    elif skor_total <= 3:
        level = "LEMAH"
        saran = "Tambahkan huruf besar, angka, dan karakter spesial"
    elif skor_total <= 5:
        level = "SEDANG"
        saran = "Cukup aman, tapi bisa lebih kuat lagi"
    else:
        level = "KUAT"
        saran = "Password kamu sudah sangat aman!"

    print(f"Level       : {level}")
    print(f"Saran       : {saran}")
    print("=" * 50)

# ── MAIN PROGRAM ──
print("=" * 50)
print("   PASSWORD STRENGTH CHECKER")
print("   Cybersecurity Mini Project")
print("   By: Gema Rajab Fauzan")
print("=" * 50)

# Test beberapa password
test_passwords = [
    "123456",
    "password123",
    "Bandung2024",
    "G3m@_S3cur3!",
    "TeknikInformatika@UTB2024!"
]

for pw in test_passwords:
    analisis_password(pw)

# Mode interaktif
print("\n" + "=" * 50)
print("Coba password kamu sendiri!")
print("(Ketik 'exit' untuk keluar)")
print("=" * 50)

while True:
    pw = input("\nMasukkan password: ")
    if pw.lower() == 'exit':
        print("Terima kasih!")
        break
    analisis_password(pw)