# Collab - Streamlit

## Menjalankan aplikasi secara lokal

1. Install Python 3.10 atau lebih baru.
2. Buka terminal pada folder project.
3. Install dependensi:

   ```bash
   pip install -r requirements.txt
   ```

4. Jalankan aplikasi:

   ```bash
   streamlit run app.py
   ```

Aplikasi akan terbuka di browser pada alamat lokal yang ditampilkan Streamlit.

## Kondisi fitur saat ini

- Landing page mengikuti struktur desain Collab pada PDF.
- Navigasi tombol Masuk dan Daftar membuka halaman form.
- Form login/registrasi memiliki validasi input dasar.
- Data akun belum disimpan ke database. Integrasi autentikasi, database, pencarian, matching, proyek, dan chat akan dibuat pada tahap berikutnya.

## Struktur

- `app.py`: halaman landing dan routing sederhana.
- `assets/style.css`: styling visual.
- `requirements.txt`: dependensi Python.
