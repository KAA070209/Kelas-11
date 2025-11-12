from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    Azka_total = int(request.form.get("Azka_total", 0))
    Azka_daftar = request.form.get("Azka_daftar", "")
    Azka_daftar = Azka_daftar.split(",") if Azka_daftar else []

    Azka_pesan = ""
    Azka_angka = None

    if request.method == "POST":
        angka_str = request.form.get("Azka_angka", "")
        if angka_str.strip() != "":   
            Azka_angka = int(angka_str)

            while True:
                if Azka_angka == 0:
                    Azka_pesan = f"<h3>Total jumlah angka: {Azka_total}</h3>"
                    break
                else:
                    Azka_total += Azka_angka
                    Azka_daftar.append(str(Azka_angka))
                    break

    return render_template("index.html",
                           Azka_total=Azka_total,
                           Azka_daftar=",".join(Azka_daftar),
                           Azka_pesan=Azka_pesan,
                           Azka_angka=Azka_angka)

if __name__ == "__main__":
    app.run(debug=True)
