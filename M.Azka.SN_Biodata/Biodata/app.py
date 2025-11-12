from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__, template_folder='templates')

@app.route('/', methods=['GET', 'POST'])
def index():
        
    if request.method == "POST":
        AzkaNIS = request.form["AzkaNIS"]
        AzkaLengkap = request.form["AzkaLengkap"]
        AzkaAsal = request.form["AzkaAsal"]
        AzkaLama = request.form["AzkaLama"]
        AzkaLamaBulan =request.form["AzkaLamaBulan"]
        AzkaJurusan = request.form["AzkaJurusan"]
        AzkaTempat = request.form['AzkaTempat']
        AzkaTanggal = request.form["AzkaTanggal"]
        AzkaJenis = request.form['AzkaJenis']
        AlamatAzka = request.form['AlamatAzka']
        AzkaHobi = request.form['AzkaHobi']


        return render_template("Hasil.html",
                                        AzkaNIS=AzkaNIS,
                                        AzkaLengkap=AzkaLengkap,
                                        AzkaAsal=AzkaAsal,
                                        AzkaLama=AzkaLama,
                                        AzkaLamaBulan=AzkaLamaBulan,
                                        AzkaJurusan=AzkaJurusan,
                                        AzkaTempat=AzkaTempat,
                                        AzkaTanggal=AzkaTanggal,
                                        AzkaJenis=AzkaJenis,
                                        AlamatAzka=AlamatAzka,
                                        AzkaHobi=AzkaHobi)
    else:
        return render_template("index.html")

    

if __name__ == '__main__':
    app.run(debug=True)
