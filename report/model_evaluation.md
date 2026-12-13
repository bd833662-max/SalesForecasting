# Model Performansı ve Değerlendirme – SalesForecasting

## 1. Makine Öğrenmesi Algoritması

Projede satışları tahmin etmek için Linear Regression algoritması kullanılmaktadır. Model üç girdi özelliğine dayanmaktadır:

- Ayın günü (Day of Month)
- Satış miktarı (Quantity)
- Birim fiyat (Unit Price)

## 2. Eğitim ve Test

Veri kümesi, train_test_split fonksiyonu kullanılarak eğitim ve test kümelerine ayrılmıştır.

Eğitim kümesi Linear Regression modelini eğitmek için, test kümesi ise modelin performansını değerlendirmek için kullanılmıştır.

## 3. Performans Ölçütü

Modeli değerlendirmek için Mean Absolute Error (MAE) metriği kullanılmıştır.

Ölçülen MAE değeri 154.71'dir.

MAE, gerçek satış değerleri ile modelin tahmin ettiği değerler arasındaki mutlak farkların ortalamasını ifade eder. Genel olarak daha düşük MAE değeri, daha düşük tahmin hatasına işaret eder.

## 4. Sonuçlar ve Sınırlamalar

Model başarıyla eğitilmiş ve test edilmiştir.

Bununla birlikte veri kümesinde yalnızca 37 geçerli kayıt bulunmaktadır. Bu nedenle değerlendirme sonucu ön değerlendirme olarak ele alınmalıdır. Daha büyük bir veri kümesi kullanılması, değerlendirme sonuçlarının güvenilirliğini ve modelin tahmin performansını artırabilir.
