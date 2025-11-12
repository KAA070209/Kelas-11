from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        jumlah_cabang_Azka = int(request.form['jumlah_cabang_Azka'])
        return redirect(url_for('input_barang', jumlah_cabang_Azka=jumlah_cabang_Azka))
    return render_template('index.html', page='home')

@app.route('/input_barang', methods=['GET', 'POST'])
def input_barang():
    jumlah_cabang_Azka = int(request.args.get('jumlah_cabang_Azka', 0))

    if request.method == 'POST':
        return redirect(url_for('hasil_Azka'))

    return render_template('index.html', page='input_barang', jumlah_cabang_Azka=jumlah_cabang_Azka)

@app.route('/hasil_detail', methods=['GET', 'POST'])
def hasil_detail():
    if request.method == 'POST' and 'lanjut' in request.form:
        jumlah_cabang_Azka = int(request.form['jumlah_cabang_Azka'])
        data_Azka = []

        for i in range(jumlah_cabang_Azka):
            jumlah_barang_Azka = int(request.form[f'jumlah_barang_Azka_{i}'])
            data_Azka.append(jumlah_barang_Azka)

        return render_template('index.html', page='detail_barang', jumlah_cabang_Azka=jumlah_cabang_Azka, data_Azka=data_Azka)
    return redirect(url_for('home'))

@app.route('/hasil_Azka', methods=['POST'])
def hasil_Azka():
    jumlah_cabang_Azka = int(request.form['jumlah_cabang_Azka'])
    grand_total_Azka = 0
    hasil_data_Azka = []

    for i in range(jumlah_cabang_Azka):
        jumlah_barang_Azka = int(request.form[f'jumlah_barang_Azka_{i}'])
        cabang_data_Azka = []
        total_cabang_Azka = 0
        for j in range(jumlah_barang_Azka):
            nama_Azka = request.form[f'nama_Azka_{i}_{j}']
            harga_Azka = int(request.form[f'harga_Azka_{i}_{j}'])
            qty_Azka = int(request.form[f'qty_Azka_{i}_{j}'])
            total_Azka = harga_Azka * qty_Azka
            total_cabang_Azka += total_Azka
            cabang_data_Azka.append({'no': j + 1, 'nama': nama_Azka, 'harga': harga_Azka, 'qty': qty_Azka, 'total': total_Azka})
        hasil_data_Azka.append({'cabang': i + 1, 'barang': cabang_data_Azka, 'total_cabang': total_cabang_Azka})
        grand_total_Azka += total_cabang_Azka

    return render_template('index.html', page='hasil_Azka', hasil_data_Azka=hasil_data_Azka, grand_total_Azka=grand_total_Azka)

if __name__ == '__main__':
    app.run(debug=True)
