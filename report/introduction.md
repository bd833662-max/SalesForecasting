# Giriş – SalesForecasting

## 1. Problem Tanımı

Satış tahmini, işletmelerin gelecekteki satışları öngörmesine ve daha doğru iş kararları almasına yardımcı olduğu için önemli bir süreçtir.

SalesForecasting projesi, geçmiş satış verilerini ve makine öğrenmesi tekniklerini kullanarak satış tahmini yapan bir sistem geliştirmeyi amaçlamaktadır.

## 2. Veritabanı Seçimi

Veritabanı yönetim sistemi olarak PostgreSQL seçilmiştir. PostgreSQL, SQL sorgularını destekleyen ilişkisel bir veritabanıdır ve güvenilir veri saklama olanağı sunar.

Bu projede PostgreSQL, satış kayıtlarını ve tahmin sonuçlarını ayrı tablolarda saklamaktadır.

## 3. Projenin Amacı

Projenin temel amacı, bir makine öğrenmesi modelini veritabanı ile entegre etmektir.

Uygulama geçmiş satış verilerini doğrudan PostgreSQL veritabanından alır, verileri işler ve satış tahmini yapmak için Linear Regression modelini kullanır. Daha sonra tahmin sonuçları tekrar veritabanına kaydedilir.

## 4. Araştırma Sorusu

Geçmiş satış verilerini almak, satış tahmini yapmak ve tahmin sonuçlarını saklamak amacıyla bir makine öğrenmesi modeli PostgreSQL veritabanı ile nasıl entegre edilebilir?

## 5. Gerçek Hayattaki Kullanım Alanları

Satış tahmini; perakende mağazalarında, süpermarketlerde, e-ticaret platformlarında ve gelecekteki satışları öngörerek operasyonlarını planlaması gereken diğer işletmelerde kullanılabilir.
