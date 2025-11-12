from flask import Flask, render_template, request, url_for

app = Flask(__name__, template_folder='templates')


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/proses", methods=["GET", "POST"])
def proses():
    AzkaPelanggan = request.form['AzkaPelanggan']
    AzkaPaket = int (request.form['AzkaPaket'])
    AzkaLangganan = int (request.form['AzkaLangganan'])
    AzkaKouta = int (request.form['AzkaKouta'])
    AzkaWaktu = request.form['AzkaWaktu']
    #Aturan Kategori Paket
    if AzkaPaket >= 50 and AzkaKouta >= 200:
        AzkaKategori = "Paket Premium"
        AzkaHarga = 500000
    elif AzkaPaket >= 30 and AzkaKouta >= 100:
        AzkaKategori = "Paket Gold"
        AzkaHarga = 350000
    elif AzkaPaket >= 10 and AzkaKouta >= 50:
        AzkaKategori = "Paket Silver"
        AzkaHarga = 200000
    else:
        AzkaKategori = "Paket Basic"
        AzkaHarga = 100000
    
    #Diskon
    if AzkaLangganan >= 24 :
        AzkaDiskon = 50000
    elif AzkaLangganan >= 12:
        AzkaDiskon = 25000

    if AzkaWaktu == "Ya":
        AzkaDiskon += 15000

    AzkaTotal = int (AzkaHarga - AzkaDiskon)

    return render_template('index.html',AzkaPelanggan=AzkaPelanggan,
                                        AzkaKategori=AzkaKategori,
                                        AzkaHarga=AzkaHarga,
                                        AzkaDiskon=AzkaDiskon,
                                        AzkaTotal=AzkaTotal)


if __name__ == '__main__':
    app.run(debug=True)
