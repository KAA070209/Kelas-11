from flask import Flask, render_template, request

app = Flask(__name__, template_folder='templates')

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/", methods=["POST"])
def proses():
    AzkaNama = request.form["AzkaNama"]
    AzkaStatus = request.form["AzkaStatus"]
    AzkaGaji = int(request.form["AzkaGaji"])
    AzkaLembur = request.form["AzkaLembur"]
    AzkaJam = int(request.form["AzkaJam"])

    if AzkaStatus == "Tetap":
        if AzkaGaji >= 5000000:
            AzkaBonus = int(AzkaGaji * 0.1)
        else:
            AzkaBonus = int(AzkaGaji * 0.05)

    elif AzkaStatus == "Kontrak":
        if AzkaGaji >= 5000000:
            AzkaBonus = int(AzkaGaji * 0.03)
        else:
            AzkaBonus = 0 

    else:
        AzkaStatus = "Data Tidak Sesuai"
        AzkaBonus = 0

    if AzkaLembur == "Iya":
        if AzkaJam >= 10 :
            AzkaTambahan = 200000
        elif AzkaJam < 10 and AzkaJam >= 1 :
            AzkaTambahan = 100000
        else:
            AzkaLembur = "Data Tidak Valid"
            AzkaTambahan = 0

    elif AzkaLembur == "Tidak":
        AzkaTambahan = 0
    else:
        AzkaLembur = "Data Tidak Valid"
        AzkaTambahan = 0

    AzkaGajiKotor = AzkaGaji + AzkaBonus + AzkaTambahan
    AzkaPajak = int(AzkaGajiKotor * 0.02)  
    AzkaGajiBersih = AzkaGajiKotor - AzkaPajak

    return render_template(
        "index.html",
        AzkaNama=AzkaNama,
        AzkaStatus=AzkaStatus,
        AzkaGaji=AzkaGaji,
        AzkaBonus=AzkaBonus,
        AzkaJam=AzkaJam,
        AzkaTambahan=AzkaTambahan,
        AzkaGajiKotor=AzkaGajiKotor,
        AzkaPajak=AzkaPajak,
        AzkaGajiBersih=AzkaGajiBersih
    )

if __name__ == '__main__':
    app.run(debug=True)
