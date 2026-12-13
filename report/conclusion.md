# Sonuç ve Değerlendirme – SalesForecasting

## 1. Proje Özeti

SalesForecasting projesinde satış verilerini saklamak için PostgreSQL, satış tahmini yapmak için ise Linear Regression modeli kullanılmıştır.

## 2. Projenin Güçlü Yönleri

- Satış verileri ilişkisel bir veritabanında saklanmaktadır.
- Uygulama verileri SQL sorguları aracılığıyla veritabanından almaktadır.
- Tahmin sonuçları tekrar PostgreSQL veritabanına kaydedilmektedir.
- Streamlit kullanıcıya basit bir arayüz sunmaktadır.

## 3. Sınırlamalar

- Mevcut veri kümesinde sınırlı sayıda satış kaydı bulunmaktadır.
- Daha fazla geçmiş satış verisi kullanılması tahmin performansını artırabilir.
- Linear Regression karmaşık satış eğilimlerini her zaman yeterince temsil edemeyebilir.

## 4. Gelecekte Yapılabilecek İyileştirmeler

- Daha büyük bir satış veri kümesi kullanmak.
- Farklı makine öğrenmesi algoritmalarını denemek.
- Tahmin performansını geliştirmek.
- Sistemin daha büyük miktarda satış verisini desteklemesini sağlamak.
