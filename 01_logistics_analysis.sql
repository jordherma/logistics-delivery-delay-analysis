-- ============================================================================
-- PROYEK PORTOFOLIO: ANALISIS OPERASIONAL LOGISTIK & KETERLAMBATAN PENGIRIMAN
-- Database: logistics_portfolio.db | Tabel: orders
-- ============================================================================

-- 1. RINGKASAN KINERJA PENGIRIMAN KESELURUHAN (OVERALL KPI)
SELECT 
    delivery_status,
    COUNT(*) AS total_pesanan,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM orders), 2) AS persentase
FROM orders
GROUP BY delivery_status
ORDER BY total_pesanan DESC;


-- 2. ANALISIS PERFORMA MODA PENGIRIMAN (SHIPPING MODE)
-- Mengecek moda mana yang memiliki tingkat risiko keterlambatan tertinggi
SELECT 
    shipping_mode,
    COUNT(*) AS total_pesanan,
    SUM(late_delivery_risk) AS total_terlambat,
    ROUND(100.0 * SUM(late_delivery_risk) / COUNT(*), 2) AS persentase_terlambat,
    ROUND(AVG(days_shipping_real), 2) AS rata_rata_hari_aktual,
    ROUND(AVG(days_shipment_scheduled), 2) AS rata_rata_hari_estimasi
FROM orders
GROUP BY shipping_mode
ORDER BY persentase_terlambat DESC;


-- 3. TOP 10 WILAYAH (REGION) DENGAN TINGKAT KETERLAMBATAN TERTINGGI
SELECT 
    order_region,
    COUNT(*) AS total_pesanan,
    SUM(late_delivery_risk) AS total_terlambat,
    ROUND(100.0 * SUM(late_delivery_risk) / COUNT(*), 2) AS persentase_terlambat,
    ROUND(AVG(delay_days), 2) AS rata_rata_keterlambatan_hari
FROM orders
GROUP BY order_region
HAVING COUNT(*) > 500
ORDER BY persentase_terlambat DESC
LIMIT 10;


-- 4. DAMPAK FINANSIAL & RISIKO PEMBATALAN AKIBAT KETERLAMBATAN
SELECT 
    delivery_status,
    COUNT(*) AS jumlah_transaksi,
    ROUND(SUM(sales), 2) AS total_penjualan,
    ROUND(AVG(benefit_per_order), 2) AS rata_rata_profit_per_order,
    SUM(CASE WHEN order_status = 'CANCELED' THEN 1 ELSE 0 END) AS pesanan_dibatalkan
FROM orders
GROUP BY delivery_status
ORDER BY jumlah_transaksi DESC;
