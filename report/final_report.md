SATIŞ TAHMİN SİSTEMİ

PostgreSQL ve Makine Öğrenmesi Entegrasyonu

Ders: Veritabanı
Proje Başlığı: Sales Forecasting System
Hazırlayan: [Ad Soyad]
Öğrenci Numarası: [Öğrenci Numaranız]
Tarih: Aralık 2026

⸻

1. Özet (Abstract)

Bu projenin amacı, PostgreSQL veritabanı ile makine öğrenmesi modelini entegre ederek geçmiş satış verilerinden tahmin üreten bir sistem geliştirmektir.

Projede veriler PostgreSQL veritabanında saklanmıştır. Python kullanılarak veritabanındaki satış verileri SQL sorguları aracılığıyla alınmış, temizlenmiş ve makine öğrenmesi modelinin eğitiminde kullanılmıştır.

Tahminleme için Linear Regression algoritması tercih edilmiştir. Modelin performansı Mean Absolute Error (MAE) metriği ile değerlendirilmiştir. Veri ön işleme aşamasından sonra 37 geçerli satış kaydı kullanılmış ve modelin MAE değeri 154.71 olarak ölçülmüştür.

Geliştirilen uygulamada kullanıcılar satış bilgilerini girerek tahmin alabilmekte ve elde edilen tahminler tekrar PostgreSQL veritabanına kaydedilmektedir. Böylece veritabanı ile makine öğrenmesi modeli arasında çift yönlü veri akışı sağlanmıştır.

Anahtar Kelimeler: PostgreSQL, Python, Machine Learning, Linear Regression, Sales Forecasting, Streamlit.

2. Giriş

2.1. Problem Tanımı

İşletmeler geçmiş satış verilerini analiz ederek gelecekteki satış miktarlarını tahmin etmek isterler. Doğru tahminler stok yönetimi, üretim planlaması ve işletme kararları açısından önemlidir.

Bu projede geçmiş satış verilerini kullanarak satış tahmini yapabilen bir sistem geliştirilmiştir. Sistem, veritabanında saklanan satış bilgilerini kullanarak tahmin üretmektedir.

2.2. PostgreSQL’in Tercih Edilme Nedeni

Bu projede ilişkisel veritabanı yönetim sistemi olan PostgreSQL tercih edilmiştir.

PostgreSQL’in tercih edilme nedenleri şunlardır:

* Açık kaynaklı ve ücretsiz olması.
* İlişkisel veri yönetimini desteklemesi.
* SQL sorgularını desteklemesi.
* Büyük miktarda veriyi yönetebilmesi.
* Güvenilir ve güçlü bir veritabanı sistemi olması.

PostgreSQL; e-ticaret, finans, satış yönetimi ve veri analizi gibi birçok alanda kullanılmaktadır.

2.3. Projenin Amacı

Projenin temel amaçları şunlardır:

* Satış verilerini PostgreSQL veritabanında saklamak.
* Verileri SQL sorguları ile veritabanından almak.
* Verileri makine öğrenmesi için hazırlamak.
* Linear Regression algoritması ile model eğitmek.
* Model performansını ölçmek.
* Tahmin sonuçlarını tekrar veritabanına kaydetmek.
* Kullanıcıya Streamlit arayüzü üzerinden tahmin sunmak.

2.4. Araştırma Sorusu

İlişkisel bir veritabanında saklanan geçmiş satış verileri kullanılarak makine öğrenmesi aracılığıyla satış tahmini yapılabilir mi?

3. Sistem Mimarisi

3.1. Sistem Bileşenleri

Proje aşağıdaki temel bileşenlerden oluşmaktadır:

1. Kullanıcı Arayüzü (Streamlit): Kullanıcının satış bilgilerini girdiği ve tahmin sonuçlarını görüntülediği arayüzdür.

2. Python Uygulaması: Veritabanı bağlantısını, veri işlemlerini ve model kullanımını yönetir.

3. PostgreSQL: Satış verilerinin ve tahmin sonuçlarının saklandığı veritabanıdır.

4. Makine Öğrenmesi Modeli: Satış verilerinden tahmin üretmek için Linear Regression algoritmasını kullanır.

3.2. Veri Akışı

Sistemde veri akışı aşağıdaki şekilde gerçekleşmektedir:

1. Kullanıcı Streamlit arayüzüne satış bilgilerini girer.
2. Python uygulaması PostgreSQL veritabanına bağlanır.
3. Geçmiş satış verileri SQL sorgusu ile alınır.
4. Veriler temizlenir ve makine öğrenmesi için hazırlanır.
5. Linear Regression modeli eğitilir ve test edilir.
6. Model kullanıcının girdiği bilgilere göre tahmin üretir.
7. Tahmin sonucu PostgreSQL veritabanına kaydedilir.
8. Kullanıcı tahmin sonucunu arayüzde görüntüler.

3.3. Mimari Diyagram

             USER
               |
               v
       STREAMLIT INTERFACE
               |
               v
       PYTHON APPLICATION
               |
        +------+------+
        |             |
        v             v
   POSTGRESQL     MACHINE LEARNING
    DATABASE          MODEL
        |             |
        |         LINEAR REGRESSION
        |             |
        +------<------+
               |
               v
       PREDICTION RESULT
               |
               v
       POSTGRESQL DATABASE
        (Predictions Table)

3.4. İletişim Protokolleri

Python uygulaması ile PostgreSQL arasındaki bağlantı psycopg2 kütüphanesi kullanılarak gerçekleştirilmiştir.

Verilerin alınması ve kaydedilmesi için SQL sorguları kullanılmıştır. Kullanıcı arayüzü Streamlit üzerinden çalışmaktadır.

3.5. Mimari Yapı

Proje tek makine üzerinde çalışan merkezi bir mimariye sahiptir. PostgreSQL veritabanı, Python uygulaması ve Streamlit arayüzü aynı yerel geliştirme ortamında çalıştırılmaktadır.

4. Veritabanı Tasarımı

4.1. Veritabanı Bilgileri

Projede PostgreSQL kullanılmıştır.

Veritabanı Adı: sales_forecasting

Veritabanında iki temel tablo bulunmaktadır:

4.2. Sales Tablosu

Satış bilgilerini saklamak için oluşturulmuştur.

Alan	Veri Tipi	Açıklama
id	INTEGER	Satış kaydının kimliği
sale_date	DATE	Satış tarihi
quantity	INTEGER	Satılan ürün miktarı
unit_price	NUMERIC	Ürünün birim fiyatı
total_amount	NUMERIC	Toplam satış tutarı

4.3. Predictions Tablosu

Makine öğrenmesi modelinin ürettiği tahminleri saklamak için oluşturulmuştur.

Alan	Veri Tipi	Açıklama
id	INTEGER	Tahmin kaydının kimliği
prediction_date	TIMESTAMP	Tahminin oluşturulma tarihi
predicted_sales	NUMERIC	Tahmin edilen satış değeri

4.4. İlişkiler

Sales ve Predictions tabloları farklı amaçlarla kullanılmaktadır. Sales tablosu gerçek satış verilerini, Predictions tablosu ise modelin ürettiği tahminleri saklamaktadır.

Bu tasarımda iki tablo arasında doğrudan bir foreign key ilişkisi bulunmamaktadır.

4.5. İndeks Kullanımı

Veritabanında tarih alanları üzerinde indeksler oluşturulmuştur:

* Sales tablosunda sale_date alanı.
* Predictions tablosunda prediction_date alanı.

İndeksler, tarih alanlarına göre yapılan sorguların daha verimli çalışmasına yardımcı olabilir.

4.6. Veri Yapısının Model Üzerindeki Etkisi

Projede ilişkisel tablo yapısı kullanılmıştır. Bu yapı sayesinde satış verileri düzenli sütunlar halinde saklanmakta ve SQL sorguları ile kolayca alınabilmektedir.

Düzenli tablo yapısı, Python ve Pandas kullanılarak verilerin işlenmesini kolaylaştırmaktadır. Ayrıca tarih alanları üzerindeki indeksler, tarih bazlı veri sorgularının performansını iyileştirebilir.

Ancak model performansı yalnızca veritabanı yapısına bağlı değildir. Veri miktarı, veri kalitesi ve kullanılan özellikler de tahmin başarısını etkiler.

5. Uygulama ve Kurulum

5.1. Kullanılan Teknolojiler

Projede aşağıdaki teknolojiler kullanılmıştır:

* Python
* PostgreSQL
* Streamlit
* Pandas
* NumPy
* Scikit-learn
* psycopg2
* python-dotenv
* Visual Studio Code

5.2. Yazılım Sürümleri

Yazılım	Sürüm
Python	3.15.2
PostgreSQL	18.6
Streamlit	1.68.0
Scikit-learn	1.10.0

5.3. Kurulum Adımları

1. Adım: Proje klasörünün oluşturulması

Proje dosyaları SalesForecasting klasöründe tutulmaktadır.

2. Adım: Python sanal ortamının oluşturulması

python -m venv venv

3. Adım: Sanal ortamın etkinleştirilmesi

Windows için:

venv\Scripts\activate

4. Adım: Gerekli kütüphanelerin yüklenmesi

pip install pandas numpy scikit-learn psycopg2-binary python-dotenv streamlit

5. Adım: PostgreSQL veritabanının oluşturulması

PostgreSQL üzerinde sales_forecasting isimli veritabanı oluşturulmuştur.

6. Adım: Veritabanı bağlantısının yapılandırılması

Bağlantı bilgileri .env dosyasında tutulmaktadır. Bu dosyada veritabanı sunucusu, port, kullanıcı adı, veritabanı adı ve parola gibi ayarlar bulunmaktadır.

7. Adım: Makine öğrenmesi modelinin eğitilmesi

python train_model.py

Bu komut verileri veritabanından alır, ön işleme yapar, modeli eğitir ve model dosyalarını kaydeder.

8. Adım: Uygulamanın çalıştırılması

streamlit run app.py

Bu komut Streamlit arayüzünü başlatır.

5.4. Veri Ön İşleme

Makine öğrenmesi öncesinde veriler üzerinde aşağıdaki işlemler uygulanmıştır:

* Tarih verilerinin uygun formata dönüştürülmesi.
* Sayısal sütunların kontrol edilmesi.
* Eksik değerlerin temizlenmesi.
* Tekrarlanan kayıtların kaldırılması.
* Geçersiz satış kayıtlarının filtrelenmesi.

Ön işleme sonrasında 37 geçerli satış kaydı model eğitiminde kullanılmıştır.

5.5. Makine Öğrenmesi Algoritması

Projede Linear Regression algoritması kullanılmıştır.

Modelin giriş özellikleri:

* Gün (day)
* Satış miktarı (quantity)
* Birim fiyat (unit_price)

Modelin hedef değişkeni toplam satış tutarıdır (total_sales).

Veriler eğitim ve test kümelerine ayrılmıştır. Model eğitim verileri ile eğitilmiş, test verileri ile değerlendirilmiştir.

6. Model Performansı ve Değerlendirme

Model performansını değerlendirmek için Mean Absolute Error (MAE) metriği kullanılmıştır.

MAE, gerçek değerler ile modelin tahmin ettiği değerler arasındaki mutlak farkların ortalamasını ifade eder.

Proje sonucunda elde edilen değer:

MAE = 154.71

Bu sonuç, test verilerindeki tahmin hatasının ortalama mutlak değerini göstermektedir.

Modelin mevcut veri miktarı sınırlıdır. Bu nedenle daha fazla satış verisi kullanılması, farklı özelliklerin eklenmesi ve farklı makine öğrenmesi algoritmalarının denenmesi model performansını geliştirebilir.

7. Sonuç ve Değerlendirme

Bu projede PostgreSQL veritabanı ile makine öğrenmesi algoritması entegre edilerek satış tahmin sistemi geliştirilmiştir.

Geçmiş satış verileri PostgreSQL veritabanından SQL sorguları aracılığıyla alınmış, Python ile işlenmiş ve Linear Regression modeli kullanılarak tahmin üretilmiştir.

Üretilen tahminler tekrar veritabanına kaydedilmiş ve Streamlit arayüzünde kullanıcıya gösterilmiştir.

Projenin güçlü yönleri:

* PostgreSQL ile veri yönetimi sağlanmıştır.
* Makine öğrenmesi modeli veritabanından alınan verilerle eğitilmiştir.
* Tahmin sonuçları tekrar veritabanına kaydedilmiştir.
* Streamlit ile kullanıcı dostu bir arayüz oluşturulmuştur.

Projenin sınırlamaları:

* Kullanılan satış verisi miktarı sınırlıdır.
* Linear Regression modeli tüm satış değişkenlerini temsil etmeyebilir.
* Daha fazla veri ile modelin performansı geliştirilebilir.

Gelecekte projeye daha fazla satış verisi eklenebilir, Random Forest gibi farklı algoritmalar denenebilir ve sistem daha büyük veri kümelerini destekleyecek şekilde geliştirilebilir.

Sonuç olarak proje, ilişkisel veritabanı ile makine öğrenmesi arasında çift yönlü veri akışının nasıl kurulabileceğini göstermektedir.

8. Kaynakça

1. PostgreSQL Global Development Group. (2026). PostgreSQL Documentation. https://www.postgresql.org/docs/
2. Scikit-learn Developers. LinearRegression Documentation. https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html
3. Scikit-learn Developers. train_test_split Documentation. https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html
4. Scikit-learn Developers. Mean Absolute Error Documentation. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.mean_absolute_error.html
5. Streamlit. Streamlit Documentation. https://docs.streamlit.io/
6. Pandas Development Team. Pandas Documentation. https://pandas.pydata.org/docs/
