from flask import Flask, render_template, request
 

app = Flask(__name__, template_folder='templates')
@app.route("/", methods=[ "GET"])
def index():
        return render_template ("index.html")
@app.route("/", methods=[ "POST"])
def proses():
    AzkaCuaca =request.form["AzkaCuaca"]
    AzkaSuhu = int (request.form["AzkaSuhu"])
    if AzkaCuaca == "Hujan":
        if AzkaSuhu <= 25 :
            AzkaSaran = "Bawa Payung dan jaket"
        else:
            AzkaSaran="Bawa Payung aja"
                
    elif AzkaCuaca == "Cerah":
        if AzkaSuhu > 30 :
            AzkaSaran = "Pakai Kacamata Hitam Dan minum air"
        else:
            AzkaSaran = "Nikmati Hari Ini"    
    else:
        AzkaSaran = "Data Tidak valid"
            
    return render_template ("index.html",AzkaSaran=AzkaSaran,AzkaCuaca=AzkaCuaca,AzkaSuhu=AzkaSuhu)


if __name__ == '__main__':
    app.run(debug=True)