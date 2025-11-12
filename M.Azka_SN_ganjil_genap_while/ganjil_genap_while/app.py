from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template('index.html')

@app.route("/index", methods=['POST'])
def index():
    AzkaAngka = int(request.form['AzkaAngka'])
    i = 1
    Azkajumlahgenap = 0
    Azkajumlah_ganjil = 0

    while i <= AzkaAngka:
        if i % 2 == 0:
            Azkajumlahgenap += i
        else:
            Azkajumlah_ganjil += i
        i += 1

    return render_template(
        'index.html',
        AzkaAngka=AzkaAngka,
        Azkajumlahgenap=Azkajumlahgenap,
        Azkajumlah_ganjil=Azkajumlah_ganjil
    )

if __name__ == "__main__":
    app.run(debug=True)
