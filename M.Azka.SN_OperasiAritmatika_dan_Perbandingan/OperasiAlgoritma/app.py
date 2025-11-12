from flask import Flask, render_template, request, url_for

app = Flask(__name__, template_folder='templates')

@app.route("/", methods=["GET", 'POST'])
def proses():
    azka = 5
    bazka = 10

    Azka1 = azka + bazka
    Azka2 = azka - bazka
    Azka3 = azka / bazka
    Azka4 = azka * bazka

    Azka5 = azka == bazka
    Azka6 = azka > bazka
    Azka7 = azka < bazka
    Azka8 = azka <= bazka
    Azka9 = azka >= bazka

    return render_template('index.html',
                           azka=azka,
                           bazka=bazka,
                           Azka1=Azka1,
                           Azka2=Azka2,
                           Azka3=Azka3,
                           Azka4=Azka4,
                           Azka5=Azka5,
                           Azka6=Azka6,
                           Azka7=Azka7,
                           Azka8= Azka8,
                           Azka9=Azka9)

if __name__ == '__main__':
    app.run(debug=True)
