from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/index', methods=['GET', 'POST'])
def index():
    if request.method == "POST":
        AzkaAwal= int(request.form['AzkaAwal'])
        Azkaakhir = int(request.form['Azkaakhir'])
        
        Azkacek= []
        Azkaangka=[]
        AzkaJumlah = 0
        for Azkaangka in range(AzkaAwal,Azkaakhir + 1,1):
            AzkaJumlah += Azkaangka
            if Azkaangka % 2 == 0 and Azkaangka % 5 == 0:
                Azkacek.append(f"{Azkaangka} : kelipatan 2 dan 5" ) 
            elif Azkaangka % 2 == 0:
                Azkacek.append(f"{Azkaangka} : kelipatan 2" ) 
            elif Azkaangka % 5 == 0:
                Azkacek.append(f"{Azkaangka} : kelipatan 5" )  
            else:
                Azkacek.append(f"{Azkaangka} : " )  

        
        return render_template('index.html',AzkaJumlah=AzkaJumlah,AzkaAwal=AzkaAwal,Azkaakhir=Azkaakhir,Azkacek=Azkacek)
    return render_template('index.html')
    
if __name__ == "__main__":
    app.run(debug=True)

