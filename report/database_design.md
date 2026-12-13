# Veritabanı Tasarımı – SalesForecasting

## 1. Veritabanı Yönetim Sistemi

Projede ilişkisel veritabanı yönetim sistemi olarak PostgreSQL kullanılmaktadır. PostgreSQL, satış kayıtlarını ve makine öğrenmesi tahminlerini saklamaktadır.

## 2. Veritabanı Tabloları

Veritabanında iki temel tablo bulunmaktadır: sales ve predictions.

### 2.1. Sales Tablosu

Sales tablosu geçmiş satış bilgilerini saklamaktadır.

| Sütun | Veri Tipi | Açıklama |
|---|---|---|
| id | INTEGER | Birincil anahtar |
| sale_date | DATE | Satış tarihi |
| quantity | INTEGER | Satılan ürün miktarı |
| unit_price | NUMERIC | Bir ürünün birim fiyatı |
| total_amount | NUMERIC | Toplam satış tutarı |

### 2.2. Predictions Tablosu

Predictions tablosu, makine öğrenmesi modelinin ürettiği sonuçları saklamaktadır.

| Sütun | Veri Tipi | Açıklama |
|---|---|---|
| id | INTEGER | Birincil anahtar |
| prediction_date | TIMESTAMP | Tahminin oluşturulduğu tarih ve saat |
| predicted_sales | NUMERIC | Tahmin edilen satış değeri |

## 3. Tablolar Arasındaki İlişkiler

Sales ve predictions tabloları birbirinden bağımsız tablolardır. Mevcut tasarımda aralarında doğrudan bir foreign key (yabancı anahtar) ilişkisi bulunmamaktadır.

Uygulama geçmiş satış verilerini sales tablosundan okumakta ve modelin tahminlerini predictions tablosuna kaydetmektedir.

## 4. İndeksler

Her iki tabloda kayıtları benzersiz biçimde tanımlamak için birincil anahtarlar kullanılmaktadır.

sale_date alanındaki bir indeks, satış kayıtlarını tarihe göre getiren sorguların performansını artırabilir.

prediction_date alanındaki bir indeks ise en son tahminleri getiren sorguların performansını artırabilir.

## 5. Tasarım Kararları

PostgreSQL, güvenilir ilişkisel veri saklama olanağı sunması ve SQL sorgularını desteklemesi nedeniyle seçilmiştir.

Satış verileri ile tahmin sonuçları ayrı tablolarda saklanarak veritabanının düzenli kalması ve geçmiş satışlar ile tahmin sonuçlarının kolayca sorgulanması amaçlanmıştır.
