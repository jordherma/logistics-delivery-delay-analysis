import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Mengatur gaya visual agar bersih dan minimalis
sns.set_theme(style="ticks")
plt.rcParams['figure.dpi'] = 300
plt.rcParams['font.sans-serif'] = 'Arial'

# 1. Mengambil data dari database SQLite
conn = sqlite3.connect('logistics_portfolio.db')
df = pd.read_sql_query("SELECT * FROM orders", conn)
conn.close()

# --- GRAFIK 1: Proporsi Status Pengiriman (Fokus pada masalah utama) ---
plt.figure(figsize=(8, 5))
status_counts = df['delivery_status'].value_counts()

# Hanya menyorot 'Late delivery' dengan merah marun kalem, sisanya abu-abu lembut
colors_1 = ['#b03a2e', '#d5d8dc', '#d5d8dc', '#d5d8dc']
ax1 = sns.barplot(x=status_counts.index, y=status_counts.values, hue=status_counts.index, palette=colors_1, legend=False)

plt.title('Distribusi Status Pengiriman Keseluruhan (180.519 Pesanan)', fontsize=12, fontweight='bold', pad=15, color='#2c3e50')
plt.ylabel('Jumlah Pesanan', fontsize=10, color='#34495e')
plt.xlabel('')
plt.ylim(0, 115000)
sns.despine()

for p in ax1.patches:
    persen = f'{100 * p.get_height() / len(df):.1f}%'
    ax1.annotate(f'{int(p.get_height()):,}\n({persen})', (p.get_x() + p.get_width() / 2., p.get_height() + 1500),
                 ha='center', va='bottom', fontsize=9, fontweight='bold', color='#2c3e50')

plt.tight_layout()
plt.savefig('chart1_delivery_status.png')
plt.close()

# --- GRAFIK 2: Persentase Keterlambatan per Moda Pengiriman ---
mode_perf = df.groupby('shipping_mode').agg(
    late_rate=('late_delivery_risk', lambda x: x.mean() * 100)
).sort_values('late_rate', ascending=False).reset_index()

plt.figure(figsize=(8, 5))
# Sorot 2 moda tertinggi dengan biru navy tua, sisanya biru keabu-abuan
colors_2 = ['#1f4e78', '#2e75b6', '#8faadc', '#b4c6e7']
ax2 = sns.barplot(data=mode_perf, x='shipping_mode', y='late_rate', hue='shipping_mode', palette=colors_2, legend=False)

plt.title('Tingkat Risiko Keterlambatan (%) Berdasarkan Moda Pengiriman', fontsize=12, fontweight='bold', pad=15, color='#2c3e50')
plt.ylabel('Persentase Terlambat (%)', fontsize=10, color='#34495e')
plt.xlabel('')
plt.ylim(0, 110)
sns.despine()

for p in ax2.patches:
    ax2.annotate(f'{p.get_height():.2f}%', (p.get_x() + p.get_width() / 2., p.get_height() + 2),
                 ha='center', va='bottom', fontsize=9.5, fontweight='bold', color='#2c3e50')

plt.tight_layout()
plt.savefig('chart2_shipping_mode_late.png')
plt.close()

# --- GRAFIK 3: Top 10 Wilayah dengan Tingkat Keterlambatan Tertinggi ---
region_perf = df.groupby('order_region').filter(lambda x: len(x) > 500)
region_summary = region_perf.groupby('order_region')['late_delivery_risk'].mean().mul(100).sort_values(ascending=False).head(10).reset_index()

plt.figure(figsize=(9, 5))
# Menggunakan satu warna biru slate korporat yang konsisten untuk semua batang peringkat
ax3 = sns.barplot(data=region_summary, y='order_region', x='late_delivery_risk', color='#3b6998')

plt.title('Top 10 Wilayah dengan Tingkat Keterlambatan Tertinggi', fontsize=12, fontweight='bold', pad=15, color='#2c3e50')
plt.xlabel('Persentase Terlambat (%)', fontsize=10, color='#34495e')
plt.ylabel('')
plt.xlim(0, 68)
sns.despine()

for p in ax3.patches:
    ax3.annotate(f'{p.get_width():.2f}%', (p.get_width() + 0.8, p.get_y() + p.get_height() / 2.),
                 ha='left', va='center', fontsize=9, fontweight='bold', color='#2c3e50')

plt.tight_layout()
plt.savefig('chart3_top10_regions.png')
plt.close()

print("Selesai! Ketiga grafik telah diperbarui dengan palet warna natural.")
