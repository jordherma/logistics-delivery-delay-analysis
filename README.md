Analisis Keterlambatan Pengiriman & Evaluasi SLA Logistik


Tentang Proyek Ini

Dalam bisnis ritel dan e-commerce, barang yang sampai terlambat sering kali jadi alasan utama pelanggan kecewa atau bahkan membatalkan pesanan. Lewat proyek ini, saya mencoba membedah 180.519 data transaksi pengiriman untuk mencari tahu di mana sebenarnya letak hambatan operasionalnya—apakah memang kurirnya yang lambat, atau justru sistem janji pengirimannya yang kurang realistis.

Alat yang Dipakai

• Python (pandas, matplotlib, seaborn) — Dipakai di tahap awal untuk merapikan data mentah, membuang duplikat, mengecek anomali tanggal kirim, dan membuat grafik eksplorasi.
• SQL (SQLite) — Dipakai untuk menghitung metrik keterlambatan per layanan pengiriman, mencari wilayah paling bermasalah, dan melihat dampaknya ke profit.
• Microsoft Excel — Dipakai untuk merangkum data lewat Pivot Table dan menyusun dashboard interaktif lengkap dengan Slicer.

Apa Saja yang Ditemukan?

1. Lebih dari separuh pengiriman terlambat
Dari total 180.519 pesanan, ternyata 54,83% (98.977 pesanan) berstatus terlambat (Late delivery). Pengiriman yang benar-benar tiba tepat waktu sesuai jadwal (Shipping on time) cuma ada di angka 17,84%.
2. Masalah utama bukan di kurir, tapi di janji estimasi (SLA) layanan ekspres
Awalnya saya menduga keterlambatan paling sering terjadi di layanan reguler yang murah. Faktanya justru terbalik:
	• First Class punya tingkat keterlambatan paling parah, tembus 95,32%. Rata-rata paket sebenarnya sampai dalam 2 hari, tapi sistem menjanjikan tiba dalam 1 hari.
	• Second Class terlambat sebesar 76,63% dengan rata-rata waktu sampai 3,99 hari (padahal janji estimasinya 2 hari).
	• Standard Class malah paling aman dengan keterlambatan terendah (38,07%) karena waktu sampainya (4 hari) memang sesuai dengan estimasi awal (4 hari).
Intinya: Performa pengiriman sebenarnya cukup konsisten, tapi sistem memberikan janji waktu terlalu mepet untuk layanan ekspres sehingga hampir semua paketnya tercatat terlambat.
3. Wilayah dengan risiko keterlambatan tertinggi
Jika dilihat per wilayah tujuan, kawasan Central Africa (57,96%), South Asia (56,27%), dan East Africa (55,94%) mencatat persentase keterlambatan paling tinggi dibanding wilayah lainnya.

Saran Perbaikan untuk Operasional

• Sesuaikan ulang estimasi waktu di sistem (Kalibrasi SLA): Ubah tampilan estimasi waktu pengiriman untuk First Class menjadi 2 hari dan Second Class menjadi 3–4 hari agar ekspektasi pelanggan sesuai dengan kapasitas asli di lapangan.
• Evaluasi gudang dan mitra kurir di area merah: Lakukan pengecekan khusus pada alur keluar-masuk barang di wilayah dengan keterlambatan di atas 55% (terutama rute Afrika dan Asia Selatan).
• Kirim pemberitahuan proaktif sebelum pelanggan komplain: Untuk pesanan bernilai besar yang terdeteksi berisiko telat, sistem bisa otomatis mengirim notifikasi beserta kompensasi kecil (seperti voucher ongkir) agar pelanggan tidak membatalkan transaksi.

Grafik Hasil Analisis (Python)


Distribusi Status Pengiriman	Risiko Keterlambatan per Moda	Top 10 Wilayah Terlambat		


Daftar File di Repositori Ini

• clean_and_prepare.py — Kode Python untuk membersihkan data mentah dan memasukkannya ke SQLite.
• 01_logistics_analysis.sql — Kumpulan kueri SQL untuk menjawab pertanyaan analisis.
• 02_eda_visualization.py — Kode Python untuk membuat tiga grafik di atas.
• 03_logistics_dashboard.xlsx — File Excel berisi Pivot Table dan Dashboard interaktif.