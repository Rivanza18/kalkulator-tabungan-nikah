from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    hasil = None

    if request.method == "POST":

        a = int(request.form["a"])
        b = int(request.form["b"])
        c = int(request.form["c"])
        d = int(request.form["d"])
        e = int(request.form["e"])
        f = int(request.form["f"])

        total_tabungan = a + b
        total_perbulan = c + d
        total = total_tabungan + total_perbulan * e

        if total >= f:
            status = "🎉 Selamat! Target tercapai."
            saran = ""
        else:
            bulan = (f - total_tabungan) / total_perbulan
            tambahan = (f - total) / e

            status = "Target belum tercapai."

            saran = (
                f"Perkiraan waktu yang dibutuhkan: {bulan:.1f} bulan.<br>"
                f"Atau tambahkan tabungan Rp {tambahan:,.0f}/bulan."
            )

        hasil = {
            "awal": total_tabungan,
            "perbulan": total_perbulan,
            "total": total,
            "status": status,
            "saran": saran
        }

    return render_template("index.html", hasil=hasil)

if __name__ == "__main__":
    app.run(debug=True)