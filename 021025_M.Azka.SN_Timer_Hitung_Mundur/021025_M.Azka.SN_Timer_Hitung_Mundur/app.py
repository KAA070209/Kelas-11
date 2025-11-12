from flask import Flask, render_template, request
from flask import request as req
import time

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    azka_detik = None
    azka_stopped = False

    if request.method == "POST":
        azka_input_detik = request.form.get("detik")
        if azka_input_detik and azka_input_detik.isdigit():
            azka_detik = int(azka_input_detik)

        if azka_detik is None:
            if "detik" in req.args and req.args.get("detik") and req.args.get("detik").isdigit():
                azka_detik = int(req.args.get("detik"))
            if "stopped" in req.args:
                azka_stopped = req.args.get("stopped") == "true"

        if azka_detik is not None:
            while azka_detik < 0:
                azka_detik = 0
    else:
        if "detik" in req.args and req.args.get("detik") and req.args.get("detik").isdigit():
            azka_detik = int(req.args.get("detik"))
        if "stopped" in req.args:
            azka_stopped = req.args.get("stopped") == "true"
        if azka_detik is not None:
            while azka_detik < 0:
                azka_detik = 0

    return render_template("index.html", azka_detik=azka_detik, azka_stopped=azka_stopped)


if __name__ == "__main__":
    app.run(debug=True)
