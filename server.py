from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Dompet Digital Lab</h1>
    <p>Ini hanya simulasi edukasi.</p>
    <h2>Saldo latihan: Rp100.000</h2>
    """

if __name__ == "__main__":
    app.run()