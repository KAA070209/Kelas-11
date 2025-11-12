from flask import Flask, render_template, request, url_for

app = Flask(__name__, template_folder='templates')


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/proses", methods=["GET", "POST"])
def proses():
    AzkaPasien = request.form["AzkaPasien"]
    AzkaUmur = int(request.form["AzkaUmur"])
    AzkaJenis = request.form["AzkaJenis"]
    AzkaTingkat = request.form["AzkaTingkat"]
    AzkaRiwayat = request.form["AzkaRiwayat"]
    AzkaPoli = request.form["AzkaPoli"]
    AzkaKeluhan = request.form["AzkaKeluhan"]
    if AzkaPoli == "Umum":
        if AzkaUmur >= 50 and AzkaRiwayat == "Iya"  :
            AzkaDokter = "Dr. Andi (Spesialis Penyakit Dalam)"
            AzkaHarga = 200000
        elif AzkaUmur >= 50 and AzkaTingkat == "Berat":
            AzkaDokter = "Dr. Budi (Dokter senior Umum)"
            AzkaHarga = 180000
        elif AzkaUmur >= 50 and AzkaTingkat == "Lainnya":
            AzkaDokter = "Dr. Siti (Dokter Umum)"
            AzkaHarga = 150000
        elif AzkaUmur < 50 and AzkaTingkat == "Ringan":
            AzkaDokter = "Dr. Lilis (Dokter Umum)"
            AzkaHarga = 120000
        else:
            AzkaDokter = "Dr.  Siti (Dokter Umum)"
            AzkaHarga = 150000   
    elif AzkaPoli == "Gigi":
        if AzkaUmur < 12 :
            if AzkaTingkat == "Berat":
                AzkaDokter = "Drg. Maya (Spesialis Bedah Mulut Anak)"
                AzkaHarga = 250000
            else:
                AzkaDokter = "Drg. Lina (Spesialis Gigi Anak)"
                AzkaHarga = 200000 
        else:
            if AzkaRiwayat == "Iya":
                AzkaDokter = "Drg. Rian (Spesialis Perindonesia)"
                AzkaHarga = 220000 
            else:
                AzkaDokter = "Drg. Budi (Dokter Gigi Umum)"
                AzkaHarga = 180000 
    elif AzkaPoli == "Anak":
        if AzkaUmur <= 5:
            if AzkaTingkat == "Berat":
                AzkaDokter = "Dr. Rina (Spesialis Neatologi)"
                AzkaHarga = 250000
            else:
                AzkaDokter = "Dr. Rina (Spesialis Anak Balita)"
                AzkaHarga = 200000 
        else:
            if AzkaTingkat == "Sedang" or AzkaTingkat=="Berat":
                AzkaDokter = "Dr. Yusuf (Spesialis Anak Senior)"
                AzkaHarga = 220000 
            else:
                AzkaDokter = "Dr. Yusuf (Spesialis Anak)"
                AzkaHarga = 180000 
    elif AzkaPoli == "Bedah":
        if AzkaUmur > 40 :
            if AzkaRiwayat == "Iya" or AzkaTingkat=="Berat":
                AzkaDokter = "Dr. Dedi (Spesialis Bedah Senior)"
                AzkaHarga = 300000 
            else:
                AzkaDokter = "Dr. Rika (Spesialis Bedah Umum)"
                AzkaHarga = 250000 
        else:
            if AzkaTingkat=="Berat":
                AzkaDokter = "Dr. Dedi (Spesialis Bedah Senior)"
                AzkaHarga = 300000
            else:
                AzkaDokter = "Dr. Rika (Spesialis Bedah Umum)"
                AzkaHarga = 250000  
    return render_template("index.html",
                               AzkaPasien=AzkaPasien,
                               AzkaUmur=AzkaUmur,
                               AzkaHarga=AzkaHarga,
                               AzkaTingkat=AzkaTingkat,
                               AzkaRiwayat=AzkaRiwayat,
                               AzkaJenis=AzkaJenis,
                               AzkaPoli=AzkaPoli,
                               AzkaDokter=AzkaDokter,
                               AzkaKeluhan=AzkaKeluhan)

if __name__ == '__main__':
    app.run(debug=True)


