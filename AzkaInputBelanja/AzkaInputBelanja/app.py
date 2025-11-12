from flask import Flask, render_template, request

app = Flask(__name__, template_folder='templates')

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == 'POST':
        AzkaNama = request.form["AzkaNama"]
        AzkaNamaBarang = request.form["AzkaNamaBarang"]
        AzkaBarang = int (request.form["AzkaBarang"])
        AzkaJumlah = int (request.form["AzkaJumlah"])
        AzkaTotalBelanja = AzkaBarang*AzkaJumlah
        if AzkaTotalBelanja >= 50000:
            AzkaDiskon = int  (AzkaTotalBelanja*0.1)
        elif AzkaTotalBelanja >= 20000 and AzkaTotalBelanja <=50000 :
            AzkaDiskon = int (AzkaTotalBelanja*0.05)
        elif AzkaTotalBelanja < 20000 :
            AzkaDiskon = int (AzkaTotalBelanja*0)
        AzkaTotalBayar = AzkaTotalBelanja - AzkaDiskon
        return render_template("hasil.html",
                                AzkaNama=AzkaNama,
                                AzkaNamaBarang=AzkaNamaBarang,
                                AzkaBarang=AzkaBarang,
                                AzkaJumlah=AzkaJumlah,
                                AzkaTotalBelanja=AzkaTotalBelanja,
                                AzkaDiskon=AzkaDiskon,
                                AzkaTotalBayar=AzkaTotalBayar)
    else:
        return render_template("index.html")

if __name__ == '__main__':
    app.run(debug=True)

