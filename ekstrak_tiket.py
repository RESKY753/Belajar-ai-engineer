# 1. Mengambil alat 'load_dotenv' untuk membaca file rahasia .env (mirip fitur .env di Laravel)
from dotenv import load_dotenv
from pydantic import BaseModel
import json
from enum import Enum
# 2. Mengambil library resmi Google AI agar Python bisa ngobrol dengan server Gemini
from google import genai
# Mengimpor 'types' agar kita bisa mengatur konfigurasi balasan JSON di server Gemini
from google.genai import types

# 3. Menjalankan pembacaan file .env sehingga GEMINI_API_KEY siap dipakai di balik layar
load_dotenv()
# Membuat objek 'client' sebagai "pelayan" pengirim pesan yang otomatis mengantongi API Key kita
# (Kalau di PHP, baris ini sama persis seperti: $client = new GenAI\Client();)
client = genai.Client()


#class yang nanti dipanggil untuk data yang wajib diisi 
class ButuhPenanganan(BaseModel):
#membuat kunci bernama topic
    topic: str
#enum pada python
    class tingkat_urgensi(str, Enum):
        Rendah = "rendah"
        Sedang = "sedang"
        Tinggi = "tinggi"
    #mengeset default isi enum 
    urgensi: tingkat_urgensi = tingkat_urgensi.Sedang

    ringkasan_masalah: str
    butuh_admin_manusia:bool


# Daftar pesan masuk dari pelanggan (mirip array indexed di PHP)
daftar_chat = [
    "p",
    "Min, paket saya resi SPX8821 udah 4 hari nyangkut di gudang Bandung, padahal buat acara besok!",
    "Kak kemeja hitam ukuran L masih ready stok gak?",
    "tes"
]

#perulangan data pada variabel daftar chat yang dinisialisai menjadi chat
for chat in daftar_chat: 
    if  len(chat) < 5:
        print("Pesan diabaikan (spam/terlalu pendek)")
    else:

        # 5. Mengirim pesanan ke dapur server AI dan menampung hasil balasannya ke variabel 'response'
        response = client.models.generate_content(
            # Menentukan jenis otak AI yang dipakai (seri cepat & punya kuota gratis harian)
            model="gemini-3.5-flash-lite",
        # Teks data mentah yang ingin dianalisis AI
            contents= chat,
            # Memasang aturan ketat pada balasan server
            config=types.GenerateContentConfig(
                # Memaksa balasan murni berformat JSON tanpa teks pembuka/penutup
                response_mime_type="application/json",
                # Mengunci bentuk JSON agar 100% mengikuti cetakan class di atas
                response_schema=ButuhPenanganan,
            ),
            )
        # 6. Mengambil teks jawaban dari dalam objek 'response', lalu menampilkannya ke layar terminal
        # (Kalau di PHP, baris ini sama persis seperti: echo $response->text;)
        hasil = json.loads(response.text)

                # Menampilkan setiap kunci dari dictionary 'hasil' secara terpisah dan sesuai nama kolom di BaseModel
        print(f"Topik    : {hasil['topic']}")
        print(f"Urgensi  : {hasil['urgensi']}")
        print(f"Masalah  : {hasil['ringkasan_masalah']}")
        print(f"Admin    : {hasil['butuh_admin_manusia']}")
        print("-" * 40) # Mencetak garis pemisah antar tiket agar mudah dibaca