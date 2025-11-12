from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template('index.html')

@app.route("/proses", methods=['POST'])
def proses():
    AzkaKet = []
    AzkaAngka = request.form.get('AzkaAngka')
    AzkaAngka = int(AzkaAngka)
    for AzkaNilai in range(1,AzkaAngka+1):
        AzkaCek = 0
        for AzkaBilangan in range(1, AzkaNilai+1):
            if  AzkaNilai %AzkaBilangan == 0:
                AzkaCek += 1
        if AzkaCek == 2 :
            AzkaKet.append(f"{AzkaBilangan} Prima")
        else:
            AzkaKet.append(f"{AzkaBilangan} Bukan Prima")

    return render_template('index.html', AzkaAngka=AzkaAngka,AzkaKet=AzkaKet )
