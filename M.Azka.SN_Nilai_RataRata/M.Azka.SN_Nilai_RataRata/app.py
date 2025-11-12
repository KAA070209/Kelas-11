from flask import Flask, render_template, request

app = Flask(__name__, template_folder='templates')

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == 'POST':
        AzkaNamaSiswa = request.form["AzkaNamaSiswa"]
        AzkaMapel1 = request.form["AzkaMapel1"]
        AzkaMapel2 = request.form["AzkaMapel2"]
        AzkaMapel3 = request.form["AzkaMapel3"]
        AzkaNilai1 = int (request.form["AzkaNilai1"])
        AzkaNilai2 = int (request.form["AzkaNilai2"])
        AzkaNilai3 = int (request.form["AzkaNilai3"])
        AzkaHasil = int (AzkaNilai1+AzkaNilai2+AzkaNilai3)
        AzkaRataRata = int (AzkaHasil /3 )
        if AzkaRataRata >= 90 :
            AzkaKategori = "A (Sangat Baik)"
        elif AzkaRataRata >= 75 :
            AzkaKategori = "B (Baik)"
        elif AzkaRataRata >= 60 :
            AzkaKategori = "C (Cukup)"
        elif AzkaRataRata < 60 :
            AzkaKategori = "D (Kurang)"
        
        return render_template("hasil.html",
                                AzkaNamaSiswa=AzkaNamaSiswa,
                                AzkaMapel1=AzkaMapel1,
                                AzkaMapel2=AzkaMapel2,
                                AzkaMapel3=AzkaMapel3,
                                AzkaNilai1=AzkaNilai1,
                                AzkaNilai2=AzkaNilai2,
                                AzkaNilai3=AzkaNilai3,
                                AzkaKategori=AzkaKategori,
                                AzkaRataRata=AzkaRataRata)
    else:
        return render_template("index.html")



if __name__ == '__main__':
    app.run(debug=True)