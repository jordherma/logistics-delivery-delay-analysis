import pandas as pd
import sqlite3

# 1. Memuat dataset utama
file_path = 'DataCoSupplyChainDataset.csv'
df = pd.read_csv(file_path, encoding='latin1')

# 2. Memilih 16 kolom penting agar ringan dan relevan untuk analisis logistik
kolom_pilihan = [
    'Order Id',
    'Order Item Id',
    'order date (DateOrders)',
    'shipping date (DateOrders)',
    'Days for shipping (real)',
    'Days for shipment (scheduled)',
    'Delivery Status',
    'Late_delivery_risk',
    'Shipping Mode',
    'Order Status',
    'Order Region',
    'Order Country',
    'Category Name',
    'Order Item Quantity',
    'Sales',
    'Benefit per order'
]
df_clean = df[kolom_pilihan].copy()

# 3. Merapikan nama kolom menjadi format snake_case (standar SQL & Python)
df_clean.columns = [
    'order_id',
    'order_item_id',
    'order_date',
    'shipping_date',
    'days_shipping_real',
    'days_shipment_scheduled',
    'delivery_status',
    'late_delivery_risk',
    'shipping_mode',
    'order_status',
    'order_region',
    'order_country',
    'category_name',
    'quantity',
    'sales',
    'benefit_per_order'
]

# 4. Data Cleaning: Ubah format tanggal, hapus duplikat, dan buang anomali
df_clean['order_date'] = pd.to_datetime(df_clean['order_date'])
df_clean['shipping_date'] = pd.to_datetime(df_clean['shipping_date'])

df_clean = df_clean.drop_duplicates(subset=['order_id', 'order_item_id'])
df_clean = df_clean[df_clean['shipping_date'] >= df_clean['order_date']]

# 5. Tambah kolom kalkulasi selisih hari pengiriman
df_clean['delay_days'] = df_clean['days_shipping_real'] - df_clean['days_shipment_scheduled']

# 6. Simpan ke database SQLite (untuk latihan kueri SQL)
conn = sqlite3.connect('logistics_portfolio.db')
df_clean.to_sql('orders', conn, if_exists='replace', index=False)
conn.close()

# 7. Simpan ke file CSV baru yang jauh lebih ringan untuk Microsoft Excel
df_clean.to_csv('clean_logistics_excel.csv', index=False)

print("Selesai! Jumlah baris bersih:", len(df_clean))
print("File 'logistics_portfolio.db' dan 'clean_logistics_excel.csv' berhasil dibuat.")
