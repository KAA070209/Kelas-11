from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/index', methods=['GET', 'POST'])
def index():
    if request.method == "POST":
        Azkaakhir = int(request.form['Azkaakhir'])
        
        Azkacek= []
        Azkaangka=[]
        
        for Azkaangka in range(1,Azkaakhir + 1,1):
            if Azkaangka == 0:
                Azkacek.append(f"{Azkaangka} : NOL" ) 
            elif Azkaangka % 2 == 0 and Azkaangka % 5 == 0:
                Azkacek.append(f"{Azkaangka} : kelipatan 2 dan 5" ) 
            elif Azkaangka % 2 == 0:
                Azkacek.append(f"{Azkaangka} : kelipatan 2" ) 
            elif Azkaangka % 5 == 0:
                Azkacek.append(f"{Azkaangka} : kelipatan 5" )  
            else:
                Azkacek.append(f"{Azkaangka} : " )  
        return render_template('index.html',Azkaakhir=Azkaakhir,Azkacek=Azkacek)
    return render_template('index.html')
    
if __name__ == "__main__":
    app.run(debug=True)

