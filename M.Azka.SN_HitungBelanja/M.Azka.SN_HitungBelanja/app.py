from flask import Flask, render_template, request
 

app = Flask(__name__, template_folder='templates')
@app.route("/", methods=["GET", "POST"])
def index():
    return render_template("index.html")
@app.route("/proses", methods=[ "POST"])
def proses():
    if request.method == 'POST':
        AzkaPelanggan = request.form['AzkaPelanggan']
        AzkaBarang = request.form['AzkaBarang']
        AzkaHarga = int ( request.form['AzkaHarga'])
        AzkaJumlah = int( request.form['AzkaJumlah'])
        AzkaStatus = request.form['AzkaStatus']
        AzkaMetode = request.form['AzkaMetode']

        AzkaTotalBarang = AzkaHarga*AzkaJumlah
        if AzkaStatus == "Gold":
            AzkaDiskon = int (AzkaTotalBarang*0.2)
        elif AzkaStatus == "Silver":
            AzkaDiskon = int (AzkaTotalBarang*0.1)
        else:
            AzkaDiskon = int (AzkaTotalBarang*0)

        if AzkaMetode== "Transfer":
            AzkaAdmin = 2500
        else:
            AzkaAdmin = 0

        AzkaTotalBelanja = AzkaTotalBarang - AzkaDiskon + AzkaAdmin

        if AzkaTotalBelanja > 500000 and AzkaStatus=="Gold":
            AzkaVocher = "Anda Mendapatkan Vocher Bonus"
        else:
            AzkaVocher = ""

        return render_template("hasil.html",
                                AzkaPelanggan=AzkaPelanggan,
                                AzkaBarang=AzkaBarang,
                                AzkaJumlah=AzkaJumlah,
                                AzkaStatus=AzkaStatus,
                                AzkaMetode=AzkaMetode,
                                AzkaAdmin=AzkaAdmin,
                                AzkaHarga=AzkaHarga,
                                AzkaTotalBelanja=AzkaTotalBelanja,
                                AzkaTotalBarang=AzkaTotalBarang,
                                AzkaDiskon=AzkaDiskon,
                                AzkaVocher=AzkaVocher)


if __name__ == '__main__':
    app.run(debug=True)