from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector

app = Flask(__name__)
app.secret_key = 'Azka123'  

db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'db_sekolah_mazkasn'
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

@app.route('/')
def index():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM tbl_siswa_azka")
        siswa = cursor.fetchall()
        cursor.close()
        conn.close()
        return render_template('index.html', siswa=siswa)
    except Exception as e:
        return f"<h3 style='color:red'>Gagal koneksi ke database: {e}</h3>"

@app.route('/data_nilai')
def data_nilai():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""SELECT tbl_siswa_azka.nama, tbl_mapel_azka.nama_mapel, tbl_nilai_azka.nilai_harian, tbl_nilai_azka.nilai_uts, tbl_nilai_azka.nilai_uas,
            ((tbl_nilai_azka.nilai_harian + tbl_nilai_azka.nilai_uts + tbl_nilai_azka.nilai_uas)/3) AS nilai_akhir
            FROM tbl_siswa_azka, tbl_nilai_azka, tbl_mapel_azka
            WHERE tbl_nilai_azka.NIS=tbl_siswa_azka.NIS AND tbl_nilai_azka.id_mapel=tbl_mapel_azka.id_mapel;""")
        siswa = cursor.fetchall()
        cursor.close()
        conn.close()
        return render_template('data_nilai.html', siswa=siswa)
    except Exception as e:
        return f"<h3 style='color:red'>Gagal koneksi ke database: {e}</h3>"

@app.route('/proses', methods=['POST'])
def proses():
    AzkaNis = request.form['AzkaNis']
    Azkanama = request.form['Azkanama']
    Azkaalamat = request.form['Azkaalamat']
    AzkaJenis_Kelamin = request.form['AzkaJenis_Kelamin']

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM tbl_siswa_azka WHERE NIS = %s", (AzkaNis,))
    cek = cursor.fetchone()

    if cek:
        flash(f'NIS {AzkaNis} sudah terdaftar!', 'error')
        cursor.close()
        conn.close()
        return redirect(url_for('index'))

    cursor.execute("""
        INSERT INTO tbl_siswa_azka (NIS, nama, alamat, Jenis_Kelamin)
        VALUES (%s, %s, %s, %s)
    """, (AzkaNis, Azkanama, Azkaalamat, AzkaJenis_Kelamin))
    conn.commit()
    cursor.close()
    conn.close()

    flash('Data siswa berhasil disimpan!', 'success')
    return redirect(url_for('index'))

@app.route('/delete', methods=['POST'])
def delete():
    AzkaNis = request.form.get('AzkaNis')

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tbl_siswa_azka WHERE NIS = %s", (AzkaNis,))
    conn.commit()
    cursor.close()
    conn.close()

    flash(f'Data dengan NIS {AzkaNis} berhasil dihapus.')
    return redirect(url_for('index'))

@app.route('/edit/<nis>')
def edit_form(nis):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM tbl_siswa_azka WHERE NIS = %s", (nis,))
    siswa_edit = cursor.fetchone()

    cursor.execute("SELECT * FROM tbl_siswa_azka")
    semua_siswa = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('index.html', siswa=semua_siswa, siswa_edit=siswa_edit)


@app.route('/update', methods=['POST'])
def update():
    AzkaNis = request.form['AzkaNis']
    Azkanama = request.form['Azkanama']
    Azkaalamat = request.form['Azkaalamat']
    AzkaJenis_Kelamin = request.form['AzkaJenis_Kelamin']

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE tbl_siswa_azka 
        SET nama=%s, alamat=%s, Jenis_Kelamin=%s 
        WHERE NIS=%s
    """, (Azkanama, Azkaalamat, AzkaJenis_Kelamin, AzkaNis))
    conn.commit()
    cursor.close()
    conn.close()

    flash('Data siswa berhasil diperbarui!', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
