from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template('index.html')

@app.route("/proses", methods=['POST'])
def proses():
    AzkaKet = []
    AzkaAngka = request.form.get('AzkaAngka')
    if AzkaAngka and AzkaAngka.isdigit():
        AzkaAngka = int(AzkaAngka)
        for i in range(1, AzkaAngka+1):
            if i %2 == 0:
                AzkaKet.append(f"{i} Genap")
            else:
                AzkaKet.append(f"{i} Ganjil")

    return render_template('index.html', AzkaAngka=AzkaAngka,AzkaKet=AzkaKet )
