from flask import Flask, render_template, request, url_for

app = Flask(__name__, template_folder='templates')


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/proses", methods=["GET", "POST"])
def proses():
    AzkaPasien = request.form["AzkaPasien"]
    AzkaUmur = int(request.form["AzkaUmur"])
    AzkaPoli = request.form["AzkaPoli"]
    AzkaKeluhan = request.form["AzkaKeluhan"]
    if AzkaPoli == "Umum":
        if AzkaUmur >= 50 :
            AzkaDokter = "Dr. Andi (Spesialis Penyakit Dalam)"
        else:
            AzkaDokter = "Dr. Siti (Dokter Umum)"
    elif AzkaPoli == "Gigi":
        if AzkaUmur < 12 :
            AzkaDokter = "Drg. Lina (Dokter Gigi Anak)"
        else:
            AzkaDokter = "Drg. Budi (Dokter Gigi Umum)"
    elif AzkaPoli == "Anak":
        if AzkaUmur <=5 :
            AzkaDokter = "Dr. Rina (Spesialis Anak Balita)"
        else:
            AzkaDokter = "Dr. Yusuf (Spesialis Anak)"
    elif AzkaPoli == "Bedah":
        if AzkaUmur > 40 :
            AzkaDokter = "Dr. Dedi (Spesialis Bedah Senior)"
        else:
            AzkaDokter = "Drg. Rika (Spesialis Bedah Umum)"

    return render_template("index.html",
                               AzkaPasien=AzkaPasien,
                               AzkaUmur=AzkaUmur,
                               AzkaPoli=AzkaPoli,
                               AzkaDokter=AzkaDokter,
                               AzkaKeluhan=AzkaKeluhan)

if __name__ == '__main__':
    app.run(debug=True)


