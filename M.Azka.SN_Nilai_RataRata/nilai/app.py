from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template('index.html')

@app.route("/proses", methods=['POST'])
def proses():
    AzkaAngka = int(request.form['AzkaAngka'])
    return render_template('index.html', AzkaAngka=AzkaAngka)

@app.route("/rata", methods=['POST'])
def rata():
    AzkaAngka = int(request.form['AzkaAngka'])
    AzkaList = []
    for AzkaJumlah in range (1, AzkaAngka+1):
        AzkaNilai = int(request.form.get(f"AzkaNilai{AzkaJumlah}"))
        AzkaList.append(AzkaNilai)
    
    AzkaRata = sum(AzkaList) / len(AzkaList)
    return render_template('index.html', AzkaAngka=AzkaAngka, AzkaRata=AzkaRata)