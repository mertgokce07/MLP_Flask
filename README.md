# 🚗 Araç Fiyat Tahmini – Multiple Linear Regression & Flask

Bu projede, ikinci el araçların satış fiyatlarını tahmin edebilmek amacıyla
**Çoklu Doğrusal Regresyon (Multiple Linear Regression)** yöntemi kullanılmıştır.
Eğitilen makine öğrenmesi modeli, **Flask** framework’ü ile geliştirilen
basit ve kullanıcı etkileşimli bir web arayüzü üzerinden sunulmuştur.

Proje, veri ön işleme adımlarından başlayarak model eğitimi, istatistiksel analiz,
model değerlendirme ve web entegrasyonuna kadar tüm süreci kapsamaktadır.

---

## 📌 Projenin Amacı

Bu projenin amacı, araçlara ait teknik ve kullanım bilgilerini kullanarak
satış fiyatlarını tahmin edebilen bir regresyon modeli geliştirmektir.

Bu kapsamda:
- Çoklu doğrusal regresyon modeli oluşturulmuş,
- Modelin performansı farklı hata metrikleri ile değerlendirilmiş,
- Eğitilen model Flask tabanlı bir web arayüzüne entegre edilmiştir.

Proje, akademik olarak çoklu doğrusal regresyonun nasıl uygulanacağını
ve gerçek bir uygulamada nasıl kullanılabileceğini göstermeyi hedeflemektedir.

---

## 📊 Kullanılan Veri Seti

Projede kullanılan veri seti, ikinci el araçlara ait aşağıdaki bilgileri içermektedir:

- Model yılı (year)
- Kilometre bilgisi (km_driven)
- Motor hacmi (engine)
- Maksimum güç (max_power)
- Yakıt türü (fuel)
- Vites türü (transmission)
- Sahiplik durumu (owner)
- Satış fiyatı (selling_price) **[Hedef değişken]**

Veri seti, çoklu doğrusal regresyon için uygun olacak şekilde düzenlenmiştir.

---

## 🔧 Veri Ön İşleme (Data Preprocessing)

### ✔ Özellik Seçimi
- Modelde kullanılacak öznitelikler dikkatlice seçilmiştir.
- Gereksiz veya modele katkı sağlamayan değişkenler elenmiştir.
- Toplam öznitelik sayısı **7** olarak belirlenmiştir.
- Bu sayı, proje yönergesinde belirtilen *maksimum 10 öznitelik* şartını karşılamaktadır.

### ✔ Kayıp Veri Analizi
- Veri setinde eksik (NaN) değerler kontrol edilmiştir.
- Yapılan analiz sonucunda veri setinde eksik veri bulunmadığı tespit edilmiştir.
- Bu nedenle herhangi bir silme veya doldurma işlemi uygulanmamıştır.

### ✔ Kategorik Verilerin Kodlanması
Sayısal olmayan değişkenler, modelin kullanabilmesi için sayısal hale getirilmiştir:

- **Yakıt türü (fuel)** ve **vites türü (transmission)**  
  → Nominal değişkenler olduğu için sayısal kodlama uygulanmıştır.
- **Sahiplik durumu (owner)**  
  → Doğal bir sıralamaya sahip olduğu için ordinal (sıralı) kodlama yapılmıştır.

---

## 📐 Backward Elimination

Modelde kullanılan tüm bağımsız değişkenler ile **OLS (Ordinary Least Squares)** yöntemi kullanılarak ilk regresyon modeli kurulmuştur.

Her bir değişken için:
- **p-value** değerleri incelenmiştir.

Analiz sonucunda:
- Tüm değişkenlerin p-value değerlerinin **0.05’ten küçük** olduğu görülmüştür.
- İstatistiksel olarak anlamsız bir değişken bulunmadığı için herhangi bir öznitelik elenmemiştir.

Bu nedenle Backward Elimination yöntemi bu aşamada sonlandırılmıştır.

---

## 🤖 Model Eğitimi

Veri seti:
- %80 eğitim,
- %20 test
olacak şekilde ayrılmıştır.

Eğitim verisi kullanılarak **Çoklu Doğrusal Regresyon modeli** eğitilmiştir.
Model, bağımsız değişkenler ile satış fiyatı arasındaki doğrusal ilişkiyi öğrenmiştir.

---

## 📈 Model Performansının Değerlendirilmesi

Model performansı aşağıdaki metrikler kullanılarak değerlendirilmiştir:

- **R² (R Kare): 0.6718368979344246**  
  Modelin, satış fiyatındaki değişkenliğin ne kadarını açıkladığını gösterir.

- **MAE (Mean Absolute Error): 265119.87659533066**  
  Model tahminlerinin gerçek fiyatlara göre ortalama ne kadar sapma gösterdiğini ifade eder.

- **MSE (Mean Squared Error): 215105807318.91437**  
  Büyük hataları daha fazla cezalandıran hata metriğidir.

Elde edilen sonuçlar, modelin araç fiyatlarını tahmin etmede makul bir başarıya
sahip olduğunu göstermektedir.

---

## 💾 Modelin Kaydedilmesi

Eğitilen regresyon modeli, `pickle` kütüphanesi kullanılarak **model.pkl**
dosyası halinde kaydedilmiştir.

Bu sayede:
- Model yeniden eğitilmeden kullanılabilmekte,
- Flask uygulamasına doğrudan entegre edilebilmektedir.

---

## 🌐 Flask Web Arayüzü

Eğitilen model, Flask framework’ü kullanılarak geliştirilen bir web arayüzü
üzerinden kullanıcıya sunulmuştur.

Web arayüzünde:
- Kullanıcıdan araç bilgileri alınmakta,
- Girilen bilgilere göre satış fiyatı tahmin edilmekte,
- Tahmin sonucu Türk Lirası formatında kullanıcıya gösterilmektedir.

Arayüz, basit ama işlevsel olacak şekilde tasarlanmıştır.

---



