from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    AzkaNama = []
    Azkajumlah = 0

    if request.method == "POST":
        Azkajumlah = request.form.get("Azkajumlah")

        if Azkajumlah and Azkajumlah.isdigit():
            Azkajumlah = int(Azkajumlah)
            for i in range(Azkajumlah):
                AzkaNama.append(f"{i + 1}. Muhammad Azka Sa'adi Nabhan")

    return render_template("index.html", Azkajumlah=Azkajumlah, AzkaNama=AzkaNama)

if __name__ == "__main__":
    app.run(debug=True)
