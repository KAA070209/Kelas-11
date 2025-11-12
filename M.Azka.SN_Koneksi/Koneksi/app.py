from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="db_sekolah_azka"
        )
        return db 
    except mysql.connector.Error as e :
        print("gagal konek")
        return None

@app.route("/", methods=["GET", "POST"])
def index():
    db = get_db_connection()
    db.close()

if __name__ == '__main__':
    app.run(debug=True)
