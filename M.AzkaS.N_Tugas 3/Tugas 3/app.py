from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    Azkahasil = ""
    if request.method == 'POST':
        Azkabatas = int(request.form['Azkabatas'])
        for iAzka in range(Azkabatas):
            Azkaangka = 1
            for jAzka in range(iAzka + 1):
                Azkahasil += str(Azkaangka) + " "
                Azkaangka = Azkaangka * (iAzka-jAzka)//(jAzka+1)
            Azkahasil += "<br>"
    return render_template('index.html', Azkahasil=Azkahasil)

if __name__ == '__main__':
    app.run(debug=True)