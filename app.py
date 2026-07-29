
from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
    <h1>Canal de Denuncias</h1>

    <p>Bienvenido al Sistema de Gestión de Denuncias.</p>

    <button>Ingresar Denuncia</button>
    """

if __name__ == "__main__":
    app.run(debug=True)
