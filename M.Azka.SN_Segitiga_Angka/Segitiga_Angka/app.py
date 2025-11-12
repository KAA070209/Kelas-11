from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    Azkahasil = ""
    if request.method == 'POST':
        AzkaAngka1 = int(request.form['AzkaAngka1'])
        AzkaAngka2 = int(request.form['AzkaAngka2'])
        for iAzka in range(AzkaAngka1,AzkaAngka2+1):
            for jAzka in range(AzkaAngka1,iAzka+1):
                Azkahasil += str(jAzka) + " "
            Azkahasil += "<br>"
    return render_template('index.html', Azkahasil=Azkahasil)

if __name__ == '__main__':
    app.run(debug=True)