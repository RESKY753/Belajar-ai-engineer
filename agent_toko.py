
# 1. Mengambil alat 'load_dotenv' untuk membaca file rahasia .env (mirip fitur .env di Laravel)
from dotenv import load_dotenv
# Mengimpor library bawaan Python untuk memberi jeda waktu antar eksekusi
import time
# 2. Mengambil library resmi Google AI agar Python bisa ngobrol dengan server Gemini
from google import genai
# Mengimpor 'types' agar kita bisa mengatur konfigurasi balasan JSON di server Gemini
from google.genai import types

load_dotenv()
# Membuat objek 'client' sebagai "pelayan" pengirim pesan yang otomatis mengantongi API Key kita
# (Kalau di PHP, baris ini sama persis seperti: $client = new GenAI\Client();)
client = genai.Client()

# Simulasi tabel database MySQL menggunakan Dictionary Python (mirip associative array di PHP)
db_resi = {
    "SPX8821": "Paket baru disortir di Bandung.",
    "JNE9910": "Paket sedang dibawa kurir menuju alamat penerima."
}

db_stock = {
    "Layangan Sukhoi": 50,
    "Gelasan Khusus Lomba" : 10, 
    "Gelasan Salatin": 20
}

daftar_pesan = [
    "kak paket saya dengan resi SPX8821 sudah sampai mana ya?",
    "kak paket dengan resi jne9910 kapan dikirimnya ya?",
    "apakah Layangan Sukhoi Ready kak?",
    "Kak stok gelasan khusus lomba ready berapa?",
    "kak untuk layangan sukhoi dan gelasannya ready?"

]

#mendefinisikan fungsi cek stok barang yang parameternya nama_barang yang bertipe string
def CekStokBarang(nama_barang: str) -> str:
    """Mengecek stok barang berdasarkan namanya."""
    #akan menampilakn ke layar [LOG DATABASE] AI Menjalankan Query LIhat stok 10
    print(f"[LOG DATABASE] AI Menjalan kan Query Lihat stok('{nama_barang}')")

    kata_kunci = nama_barang.strip().lower()
   # Menyiapkan list kosong untuk menampung barang yang cocok (mirip array hasil SELECT di PHP)
    hasil_pencarian = []
    
    # Melakukan perulangan ke seluruh isi dictionary (mirip foreach ($db_stock as $produk => $stok) di PHP)
    for nama_produk, sisa_stok in db_stock.items():
        # Mengecek apakah kata_kunci ada di dalam nama_produk versi huruf kecil (mirip SQL LIKE '%kata_kunci%')
        if kata_kunci in nama_produk.lower():
            # Menyimpan info produk dan stoknya ke dalam list hasil_pencarian
            hasil_pencarian.append(f"{nama_produk}: sisa {sisa_stok} pcs")
            
    # Jika list hasil_pencarian ada isinya, gabungkan menjadi satu teks laporan untuk dibaca AI
    if len(hasil_pencarian) > 0:
        return ", ".join(hasil_pencarian)
    
    # Jika perulangan selesai dan tidak ada satu pun yang cocok
    return "Barang tidak ditemukan di database stok."

#mendifinisikan fungsi lacak pengiriman
def LacakPengiriman(nomor_resi: str) -> str:
    """Melacak pengiriman berdarkan nomor resi"""

    print(f"[LOG DATABASE] AI Menjalankan Query Lacak Pengiriman('{nomor_resi}')")

    kode = nomor_resi.strip().upper()

    return db_resi.get(kode, "Kode resi tidak ditemukan")




for chat in daftar_pesan : 
    if len(chat) < 5:
        print("pesan diabaikan terlalu pendek")
    else:
        try:
                        # Mengirim pertanyaan pelanggan sambil membekali AI dengan daftar fungsi yang boleh dipanggil
            response = client.models.generate_content(
                # Menggunakan model cepat Gemini
                model="gemini-3.5-flash-lite",
                # Pertanyaan dari pelanggan
                contents=chat,
                config=types.GenerateContentConfig(
                    # Aturan dasar peran CS
                    system_instruction=(
                        "Kamu adalah asisten CS toko online yang ramah. "
                        "Gunakan alat (tools) yang tersedia untuk mengecek data live sebelum menjawab pelanggan. "
                        "Aturan umum toko: Jam operasional Senin-Sabtu pukul 08.00-17.00 WIB."
                    ),
                    # Mendaftarkan nama-nama fungsi Python yang diizinkan untuk dieksekusi otomatis oleh AI
                    # Perhatikan: tulis nama fungsinya saja TANPA tanda kurung ()
                    tools=[LacakPengiriman, CekStokBarang],
                ),
            )
            # Menampilkan jawaban akhir AI setelah dia selesai mengecek fungsi database di balik layar
            print(f"Balasan AI: {response.text}")
        except Exception as e:
               # Program TIDAK crash, melainkan mengambil keputusan cadangan (fallback) ke Admin Manusia
                        print(f"[GANGGUAN SERVER AI] detail penyebab: '{e}'")
                        print("Keputusan Sistem: Otomatis alihkan tiket ke antrean Admin Manusia.")
            
                    # Memberi jeda 1 detik sebelum lanjut ke chat berikutnya agar tidak membanjiri server (Rate Limit)
        time.sleep(1)
        print("-" * 40)