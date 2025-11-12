from flask import Flask, render_template, request

app = Flask(__name__, template_folder='templates')

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == 'POST':
        AzkaNamaSiswa = request.form["AzkaNamaSiswa"]
        AzkaNilai =int (request.form["AzkaNilai"])
        AzkaPenghasilan = int (request.form["AzkaPenghasilan"])
        AzkaJumlah = int (request.form["AzkaJumlah"])
        AzkaStatus = request.form["AzkaStatus"]
        if AzkaNilai >= 85 :
            AzkaPoin1 = 30
        else:
            AzkaPoin1 = 0

        if AzkaPenghasilan <=2000000:
            AzkaPoin2 = 20
        else:
            AzkaPoin2 = 0

        if AzkaJumlah > 2 :
            AzkaPoin3 =10 
        else:
            AzkaPoin3 = 0

        if AzkaStatus != "MilikSendiri" :
            AzkaPoin4 = 10
        else:
            AzkaPoin4 = 0

        AzkaHasilAkhir = AzkaPoin1+AzkaPoin2+AzkaPoin3+AzkaPoin4

        if AzkaHasilAkhir >= 60:
            AzkaHasil= "Anda berhak mendapatkan beasiswa"
        else:
            AzkaHasil = "Belum berhak mendapatkan beasiswa"

        return render_template("hasil.html",
                                AzkaNamaSiswa=AzkaNamaSiswa,
                                AzkaNilai=AzkaNilai,
                                AzkaPenghasilan=AzkaPenghasilan,
                                AzkaJumlah=AzkaJumlah,
                                AzkaStatus=AzkaStatus,
                                AzkaHasil=AzkaHasil,
                                AzkaHasilAkhir=AzkaHasilAkhir)
    else:
        return render_template("index.html")

if __name__ == '__main__':
    app.run(debug=True)