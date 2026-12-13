# Sistem Mimarisi – SalesForecasting

## 1. Sistem Bileşenleri

SalesForecasting sistemi dört temel bileşenden oluşmaktadır:

1. **PostgreSQL Veritabanı:** Satış kayıtlarını ve tahmin edilen satış değerlerini saklar.
2. **Python:** Veritabanına bağlanır ve satış verilerini işler.
3. **Makine Öğrenmesi Modeli:** Satış tahmini yapmak için Linear Regression algoritmasını kullanır.
4. **Streamlit Arayüzü:** Kullanıcının veri girmesini ve tahmin sonuçlarını görüntülemesini sağlar.

## 2. Veri Akışı

1. Satış verileri PostgreSQL veritabanında saklanır.
2. Python, SQL sorgularını kullanarak satış verilerini veritabanından alır.
3. Veriler temizlenir ve ön işleme tabi tutulur.
4. Linear Regression modeli işlenmiş veriler kullanılarak eğitilir.
5. Kullanıcı Streamlit arayüzü üzerinden yeni satış bilgilerini girer.
6. Model beklenen satış değerini tahmin eder.
7. Tahmin sonucu tekrar PostgreSQL veritabanına kaydedilir.
8. Streamlit tahmin sonucunu kullanıcıya gösterir.

## 3. Mimari Diyagram

```text
          Kullanıcı
              |
              v
     Streamlit Arayüzü
              |
              v
       Python Uygulaması
          /        \
         v          v
 PostgreSQL      Makine Öğrenmesi
 Veritabanı          Modeli
    |             (Linear Regression)
    |                  |
    +------------------+
              |
              v
       Tahmin Sonucu
              |
              v
      PostgreSQL Veritabanı
       (Predictions Tablosu)
```

## 4. İletişim Protokolleri

Python uygulaması ile PostgreSQL arasındaki bağlantı psycopg2 kütüphanesi kullanılarak kurulmuştur. Verilerin alınması ve kaydedilmesi için SQL sorguları kullanılmaktadır. Kullanıcı arayüzü Streamlit üzerinden sunulmaktadır.

## 5. Mimari Türü

Proje, tek bir makine üzerinde çalışan merkezi bir mimariye sahiptir. PostgreSQL veritabanı verileri saklarken Python uygulaması veri işleme ve makine öğrenmesi işlemlerini yürütmektedir. Streamlit ise kullanıcı arayüzünü sağlamaktadır.
