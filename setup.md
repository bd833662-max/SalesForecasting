# Proje Kurulumu – SalesForecasting

## 1. Geliştirme Ortamı

- İşletim Sistemi: Windows
- Kod Editörü: Visual Studio Code
- Programlama Dili: Python
- Veritabanı Yönetim Sistemi: PostgreSQL
- Kullanıcı Arayüzü: Streamlit

## 2. Python Kütüphaneleri

Projede aşağıdaki Python kütüphaneleri kullanılmıştır:

- pandas
- numpy
- scikit-learn
- psycopg2-binary
- python-dotenv
- streamlit

## 3. Makine Öğrenmesi Algoritması

Satış tahmini yapmak için Linear Regression (Doğrusal Regresyon) algoritması kullanılmıştır. Tahmin işlemi gün, miktar ve birim fiyat bilgilerine dayanmaktadır.

## 4. Veritabanı Yapılandırması

Proje, `sales_forecasting` adlı yerel PostgreSQL veritabanına bağlanmaktadır.

Veritabanı bağlantı ayarları `.env` dosyasında saklanmaktadır.

## 5. Yazılım Sürümleri

- Python: 3.15.2
- PostgreSQL: 18.6
- Streamlit: 1.68.0
- Scikit-learn: 1.10.0
