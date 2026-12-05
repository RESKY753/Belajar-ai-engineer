# 1. Mengambil alat 'load_dotenv' untuk membaca file rahasia .env (mirip fitur .env di Laravel)
from dotenv import load_dotenv

# 2. Mengambil library resmi Google AI agar Python bisa ngobrol dengan server Gemini
from google import genai

# 3. Menjalankan pembacaan file .env sehingga GEMINI_API_KEY siap dipakai di balik layar
load_dotenv()

# 4. Membuat objek 'client' sebagai "pelayan" pengirim pesan yang otomatis mengantongi API Key kita
# (Kalau di PHP, baris ini sama persis seperti: $client = new GenAI\Client();)
client = genai.Client()

# 5. Mengirim pesanan ke dapur server AI dan menampung hasil balasannya ke variabel 'response'
response = client.models.generate_content(
    # Menentukan jenis otak AI yang dipakai (seri cepat & punya kuota gratis harian)
    model="gemini-3.5-flash-lite",
    # Isi perintah (prompt) yang kita kirim ke AI
    contents="Halo! Jelaskan tugas utama Applied AI Engineer dalam 2 kalimat singkat.",
)

# 6. Mengambil teks jawaban dari dalam objek 'response', lalu menampilkannya ke layar terminal
# (Kalau di PHP, baris ini sama persis seperti: echo $response->text;)
print(response.text)