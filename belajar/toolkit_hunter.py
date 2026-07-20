import socket
import ssl
import urllib.request
import urllib.error
import os
from datetime import datetime
import concurrent.futures

def bersihkan_layar():
    os.system('clear' if os.name == 'posix' else 'cls')

def pengendus_server():
    print("\n📡 === [1] MODUL PENGENDUS SERVER (RADAR) ===")
    target = input("Masukkan IP/Domain Target (Contoh: google.com): ")
    print(f"🔍 Mengetuk gerbang dasar {target}...")
    try:
        socket.create_connection((target, 80), timeout=3)
        status = "AKTIF, bos! Celah bisa dicari."
        warna = "🟢"
    except Exception:
        status = "MATI / Jalur diblokir."
        warna = "🔴"
    waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n{warna} {status}")
    with open("laporan.txt", "a") as file_log:
        file_log.write(f"[{waktu_sekarang}] [RADAR] TARGET: {target} -> {status}\n")
    print("💾 Hasil pemindaian disimpan di laporan.txt!")

def cek_satu_port(target, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1.5)
        s.connect((target, port))
        s.close()
        return port, True
    except Exception:
        return port, False

def pemindai_pintu():
    print("\n🚪 === [2] MODUL PEMINDAI PINTU (PORT SCANNER - TURBO SPEED) ===")
    target = input("Masukkan IP/Domain Target (Contoh: google.com): ")
    port_awal = int(input("Masukkan Batas Port Awal: "))
    port_akhir = int(input("Masukkan Batas Port Akhir: "))
    print(f"\n⚡ Memecah sirkuit menjadi 100 Jalur Paralel...")
    pintu_terbuka = []
    daftar_port = range(port_awal, port_akhir + 1)
    with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
        tugas = {executor.submit(cek_satu_port, target, port): port for port in daftar_port}
        for hasil_tugas in concurrent.futures.as_completed(tugas):
            port, status_terbuka = hasil_tugas.result()
            if status_terbuka:
                print(f"🟢 [TERBUKA] Port {port} berhasil ditembus!")
                pintu_terbuka.append(port)
    print(f"\n🏁 Selesai! Menemukan {len(pintu_terbuka)} pintu terbuka.")
    waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("laporan.txt", "a") as file_log:
        if pintu_terbuka:
            str_port = ", ".join(str(p) for p in sorted(pintu_terbuka))
            file_log.write(f"[{waktu_sekarang}] [SCANNER] TARGET: {target} -> TERBUKA PORT: [{str_port}]\n")
        else:
            file_log.write(f"[{waktu_sekarang}] [SCANNER] TARGET: {target} -> Tidak ada port terbuka.\n")
    print("💾 Hasil temuan port berhasil direkam ke laporan.txt!")

def pengintip_server():
    print("\n🕵️‍♂️ === [3] MODUL PENGINTIP SERVER (BANNER GRABBER) ===")
    target = input("Masukkan IP/Domain Target: ")
    pintu_port = int(input("Masukkan Nomor Port Terbuka: "))
    jawaban_singkat = "Tidak merespon kartu nama"
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(4)
        s.connect((target, pintu_port))
        pesan_ketukan = f"HEAD / HTTP/1.1\r\nHost: {target}\r\n\r\n"
        s.send(pesan_ketukan.encode())
        jawaban_server = s.recv(1024).decode('utf-8', errors='ignore')
        print("\n🟢 KARTU NAMA SERVER:")
        print("=" * 50)
        baris_log = []
        for baris in jawaban_server.split("\n")[:3]:
            if baris.strip():
                print(baris.strip())
                baris_log.append(baris.strip())
        print("=" * 50)
        jawaban_singkat = " | ".join(baris_log)
    except Exception as e:
        print(f"🔴 Gagal mengintip! Alasan: {e}")
        jawaban_singkat = f"Gagal mengintip ({e})"
    finally:
        s.close()
    waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("laporan.txt", "a") as file_log:
        file_log.write(f"[{waktu_sekarang}] [GRABBER] TARGET: {target}:{pintu_port} -> {jawaban_singkat}\n")

def cek_satu_jalur(target, jalur):
    url_lengkap = f"http://{target}/{jalur}"
    try:
        respon = urllib.request.urlopen(url_lengkap, timeout=2)
        if respon.status == 200:
            return jalur, "DITEMUKAN (200)"
    except urllib.error.HTTPError as e:
        if e.code != 404:
            return jalur, f"DIKUNCI ({e.code})"
    except Exception:
        pass
    return jalur, None

def pencari_jalur():
    print("\n📂 === [4] MODUL PENCARI JALUR (DIRECTORY BUSTER - TURBO) ===")
    target = input("Masukkan Domain Target: ")
    daftar_jalur = ["robots.txt", "admin", "login", "wp-admin", "api", "config", "backup", "index.php", "secret"]
    print(f"\n⚡ Memecah sirkuit menjadi Jalur Paralel bersamaan...")
    jalur_aktif = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
        tugas = {executor.submit(cek_satu_jalur, target, j): j for j in daftar_jalur}
        for hasil_tugas in concurrent.futures.as_completed(tugas):
            jalur, status = hasil_tugas.result()
            if status:
                if "DITEMUKAN" in status:
                    print(f"🟢 [{status}] -> /{jalur}")
                else:
                    print(f"🟡 [{status}] -> /{jalur}")
                jalur_aktif.append(f"/{jalur} ({status})")
    print("\n🏁 Pemindaian jalur selesai.")
    waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("laporan.txt", "a") as file_log:
        if jalur_aktif:
            str_jalur = ", ".join(jalur_aktif)
            file_log.write(f"[{waktu_sekarang}] [BUSTER] TARGET: {target} -> JALUR AKTIF: [{str_jalur}]\n")
        else:
            file_log.write(f"[{waktu_sekarang}] [BUSTER] TARGET: {target} -> Tidak menemukan jalur terbuka.\n")
    print("💾 Hasil temuan jalur berhasil direkam ke laporan.txt!")

def cek_sertifikat():
    print("\n🔒 === [5] MODUL PEMERIKSA SERTIFIKAT SSL ===")
    target = input("Masukkan Domain Target: ")
    konteks = ssl.create_default_context()
    status_ssl = "Tidak Terenkripsi/Error"
    try:
        with socket.create_connection((target, 443), timeout=5) as kb:
            with konteks.wrap_socket(kb, server_hostname=target) as ka:
                sertifikat = ka.getpeercert()
                habis_berlaku = sertifikat.get('notAfter')
                print("\n🟢 DATA ENKRIPSI:")
                print(f"🔒 Status: Terenkripsi Aman (HTTPS)")
                print(f"📅 Habis Berlaku: {habis_berlaku}")
                status_ssl = f"HTTPS Aktif (Expired: {habis_berlaku})"
    except Exception as e:
        print(f"🔴 Gagal! Alasan: {e}")
        status_ssl = f"Gagal Cek SSL ({e})"
    
    # 🔧 FIX BUG: Jalur penulisan file laporan sekarang sudah dibersihkan
    waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("laporan.txt", "a") as file_log:
        file_log.write(f"[{waktu_sekarang}] [SSL_CHECK] TARGET: {target} -> {status_ssl}\n")
    print("💾 Hasil enkripsi berhasil direkam ke laporan.txt!")

def cek_satu_subdomain(sub, target):
    subdomain_lengkap = f"{sub}.{target}"
    try:
        ip_hasil = socket.gethostbyname(subdomain_lengkap)
        return subdomain_lengkap, ip_hasil
    except Exception:
        return subdomain_lengkap, None

def pemindai_subdomain():
    print("\n🌿 === [7] MODUL PEMINDAI ANAK JALUR (SUBDOMAIN SCANNER) ===")
    target = input("Masukkan Domain Induk (Contoh: google.com): ")
    daftar_sub = ["www", "mail", "drive", "docs", "blog", "maps", "ns1", "news", "admin", "api"]
    print(f"\n⚡ Memecah sirkuit menjadi Jalur Paralel bersamaan...")
    print(f"🔍 Melacak anak jalur aktif dari induk {target}...\n")
    sub_ditemukan = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
        tugas = {executor.submit(cek_satu_subdomain, sub, target): sub for sub in daftar_sub}
        for hasil_tugas in concurrent.futures.as_completed(tugas):
            sub_lengkap, ip = hasil_tugas.result()
            if ip:
                print(f"🟢 [TERHUBUNG] -> {sub_lengkap} (IP: {ip})")
                sub_ditemukan.append(f"{sub_lengkap} ({ip})")
    print("\n🏁 Pelacakan anak jalur selesai.")
    waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("laporan.txt", "a") as file_log:
        if sub_ditemukan:
            str_sub = ", ".join(sub_ditemukan)
            file_log.write(f"[{waktu_sekarang}] [SUBDOMAIN] INDUK: {target} -> ANAK AKTIF: [{str_sub}]\n")
        else:
            file_log.write(f"[{waktu_sekarang}] [SUBDOMAIN] INDUK: {target} -> Tidak ada anak jalur aktif.\n")
    print("💾 Hasil temuan anak jalur berhasil direkam ke laporan.txt!")

def lihat_laporan():
    print("\n📋 === [6] MODUL PEMANTAU LOG CATATAN ===")
    print("🔍 Mencoba membaca berkas laporan.txt...\n")
    try:
        with open("laporan.txt", "r") as file_log:
            isi_catatan = file_log.read()
            if isi_catatan.strip() == "":
                print("⚪ Catatan masih kosong, bosku!")
            else:
                print("=" * 65)
                print(isi_catatan.strip())
                print("=" * 65)
    except FileNotFoundError:
        print("🔴 Berkas laporan.txt belum terbentuk!")

def main():
    while True:
        bersihkan_layar()
        print("\n" + "═" * 50)
        print("   💻 PT. BUG HUNTER INDONESIA - MOBILE TOOLKIT   ")
        print("═" * 50)
        print(" 1. Pengendus Server (Radar Keaktifan)")
        print(" 2. Pemindai Pintu  (Port Scanner - TURBO SPEED) ⚡")
        print(" 3. Pengintip Server (Banner Grabber) 📝")
        print(" 4. Pencari Jalur   (Directory Buster - TURBO) ⚡")
        print(" 5. Pemeriksa SSL   (SSL Checker) 📝🔧")
        print(" 6. Lihat Log Laporan (Log Viewer)")
        print(" 7. Pemindai Anak Jalur (Subdomain Scanner) ⚡")
        print(" 0. Matikan Sirkuit Toolkit (Keluar)")
        print("═" * 50)
        pilihan = input("Masukkan Pilihan (0-7): ")
        if pilihan == "1":
            pengendus_server()
            input("\n↩️ Tekan Enter untuk kembali...")
        elif pilihan == "2":
            pemindai_pintu()
            input("\n↩️ Tekan Enter untuk kembali...")
        elif pilihan == "3":
            pengintip_server()
            input("\n↩️ Tekan Enter untuk kembali...")
        elif pilihan == "4":
            pencari_jalur()
            input("\n↩️ Tekan Enter untuk kembali...")
        elif pilihan == "5":
            cek_sertifikat()
            input("\n↩️ Tekan Enter untuk kembali...")
        elif pilihan == "6":
            lihat_laporan()
            input("\n↩️ Tekan Enter untuk kembali...")
        elif pilihan == "7":
            pemindai_subdomain()
            input("\n↩️ Tekan Enter untuk kembali...")
        elif pilihan == "0":
            print("\n🔌 Toolkit Nonaktif. Sampai jumpa, Bosku! 😎\n")
            break
        else:
            print("\n❌ Pilihan salah!")
            input("\n↩️ Tekan Enter...")

if __name__ == "__main__":
    main()
