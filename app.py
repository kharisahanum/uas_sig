from flask import Flask, render_template, jsonify
import pandas as pd

app = Flask(__name__)

# Load dataset
df = pd.read_excel("hasil.xlsx")

# Bersihin data penting
df = df.dropna(subset=["latitude", "longitude"])

@app.route("/")
def index():
    return render_template("index.html")
@app.route("/summary")
def summary():
    return jsonify({
        "total_pengiriman": len(df),
        "total_provinsi": df["Provinsi"].nunique(),
        "total_kota": df["Kota_Kabupaten"].nunique()
    })

@app.route("/data")
def data():
    data = df[[
        "latitude",
        "longitude",
        "Kota_Kabupaten",
        "Provinsi",
        "Status_Pesanan",
        "Opsi_Pengiriman",
        "alamat_detail"
    ]].to_dict(orient="records")
    
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)
