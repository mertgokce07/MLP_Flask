# Flask web uygulaması için gerekli sınıfları içe aktarıyoruz
from flask import Flask, render_template, request

# Eğitilmiş modeli dosyadan yüklemek için pickle
import pickle

# Modele girdi verirken DataFrame kullanacağımız için pandas
import pandas as pd


# Flask uygulamasını başlatıyoruz
app = Flask(__name__)


# --------------------------------------------------
# Eğitilmiş modeli (.pkl) dosyasından yüklüyoruz
# --------------------------------------------------
with open("model.pkl", "rb") as f:
    model = pickle.load(f)
    # model artık predict() yapabilir durumda


# --------------------------------------------------
# Ana sayfa route'u (GET ve POST isteklerini kabul eder)
# --------------------------------------------------
@app.route("/", methods=["GET", "POST"])
def index():

    # Sayfa ilk açıldığında tahmin yok
    prediction = None


    # Eğer kullanıcı formu gönderirse (POST)
    if request.method == "POST":

        # --------------------------------------------------
        # Formdan gelen değerleri alıyoruz
        # Hepsi string gelir, o yüzden sayıya çeviriyoruz
        # --------------------------------------------------
        year = float(request.form["year"])                 # Araç yılı
        km_driven = float(request.form["km_driven"])       # Kilometre
        engine = float(request.form["engine"])             # Motor hacmi
        max_power = float(request.form["max_power"])       # Maksimum güç

        fuel_enc = int(request.form["fuel_enc"])           # Yakıt kodu
        transmission_enc = int(request.form["transmission_enc"])  # Vites kodu
        owner_enc = int(request.form["owner_enc"])         # Sahiplik durumu kodu


        # --------------------------------------------------
        # Modelin eğitimde kullandığı sütun sırasına
        # birebir uygun DataFrame oluşturuyoruz
        # --------------------------------------------------
        X_input = pd.DataFrame([[
            year,
            km_driven,
            engine,
            max_power,
            fuel_enc,
            transmission_enc,
            owner_enc
        ]], columns=[
            "year",
            "km_driven",
            "engine",
            "max_power",
            "fuel_enc",
            "transmission_enc",
            "owner_enc"
        ])


        # --------------------------------------------------
        # Modelden tahmin alıyoruz
        # predict() dizi döndürdüğü için [0] ile ilk değeri alıyoruz
        # --------------------------------------------------
        prediction_value = model.predict(X_input)[0]


        # --------------------------------------------------
        # Kalibrasyon:
        # Model fiyatları biraz yüksek tahmin ettiği için
        # sonucu %20 düşürüyoruz
        # --------------------------------------------------
        prediction_value = prediction_value * 0.8


        # --------------------------------------------------
        # Tahmini Türk Lirası formatına çeviriyoruz
        # 1.336.348,54 şeklinde göstermek için
        # --------------------------------------------------
        prediction = f"{prediction_value:,.2f}" \
            .replace(",", "X") \
            .replace(".", ",") \
            .replace("X", ".")


    # --------------------------------------------------
    # index.html dosyasını render ediyoruz
    # prediction değişkenini HTML'e gönderiyoruz
    # --------------------------------------------------
    return render_template("index.html", prediction=prediction)


# --------------------------------------------------
# Flask uygulamasını çalıştırma
# --------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
