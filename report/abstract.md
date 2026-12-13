# Özet

SalesForecasting projesinin amacı, makine öğrenmesi ve veritabanı entegrasyonunu kullanarak basit bir satış tahmin sistemi geliştirmektir.

Sistem, geçmiş satış kayıtlarını ve tahmin sonuçlarını PostgreSQL veritabanında saklamaktadır. Python, satış verilerini doğrudan veritabanından almak, ön işleme tabi tutmak ve Linear Regression modelini eğitmek için kullanılmaktadır. Streamlit ise kullanıcıların satış bilgilerini girebildiği ve tahmin edilen satış değerlerini görüntüleyebildiği bir arayüz sağlamaktadır.

Model, toplam satış tutarını tahmin etmek için gün (day), miktar (quantity) ve birim fiyat (unit_price) özelliklerini girdi olarak kullanmaktadır. Uygulama ayrıca tahmin sonuçlarını tekrar PostgreSQL veritabanına kaydetmektedir.

Model, Mean Absolute Error (MAE) metriği ile değerlendirilmiştir. Ölçülen MAE değeri yaklaşık 154.71'dir. Ancak mevcut veri kümesindeki kayıt sayısı sınırlı olduğundan bu sonuç dikkatli yorumlanmalıdır. Veri ön işleme sonrasında 37 geçerli satış kaydı kullanılmıştır.

Proje, ilişkisel bir veritabanının makine öğrenmesi modeliyle nasıl entegre edilebileceğini; verilerin nasıl alınabileceğini, tahminlerin nasıl üretilebileceğini ve sonuçların nasıl saklanabileceğini göstermektedir.
