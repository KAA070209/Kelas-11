from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        jumlah_kelas_Azka = int(request.form['jumlah_kelas_Azka'])
        jumlah_siswa_Azka = int(request.form['jumlah_siswa_Azka'])
        return redirect(url_for('input_nilai', jumlah_kelas_Azka=jumlah_kelas_Azka, jumlah_siswa_Azka=jumlah_siswa_Azka))
    return render_template('index.html', page='home_Azka')


@app.route('/input_nilai', methods=['GET', 'POST'])
def input_nilai():
    jumlah_kelas_Azka = int(request.args.get('jumlah_kelas_Azka', 0))
    jumlah_siswa_Azka = int(request.args.get('jumlah_siswa_Azka', 0))
    return render_template('index.html', page='input_Azka',
                           jumlah_kelas_Azka=jumlah_kelas_Azka,
                           jumlah_siswa_Azka=jumlah_siswa_Azka)


@app.route('/hasil', methods=['POST'])
def hasil():
    jumlah_kelas_Azka = int(request.form['jumlah_kelas_Azka'])
    jumlah_siswa_Azka = int(request.form['jumlah_siswa_Azka'])

    data_kelas_Azka = {}
    rata_per_kelas_Azka = {}

    for i in range(jumlah_kelas_Azka):
        nama_kelas_Azka = f"Kelas {i+1} "
        data_kelas_Azka[nama_kelas_Azka] = []
        total_Azka = 0
        for j in range(jumlah_siswa_Azka):
            Azkanama = request.form[f'Azkanama_{i}_{j}']
            Azkanilai = float(request.form[f'Azkanilai_{i}_{j}'])
            data_kelas_Azka[nama_kelas_Azka].append((Azkanama, Azkanilai))
            total_Azka += Azkanilai
        rata_per_kelas_Azka[nama_kelas_Azka] = total_Azka / jumlah_siswa_Azka

    return render_template('index.html', page='hasil_Azka',
                           data_kelas_Azka=data_kelas_Azka,
                           rata_per_kelas_Azka=rata_per_kelas_Azka)


if __name__ == '__main__':
    app.run(debug=True)