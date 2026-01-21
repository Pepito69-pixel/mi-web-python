from flask import Flask, render_template, request

app = Flask(__name__)

USUARIO = "admin"
CONTRASENA = "1234"

@app.route("/", methods=["GET", "POST"])
def login():
    mensaje = None

    if request.method == "POST":
        user = request.form["usuario"]
        password = request.form["password"]

        if user == USUARIO and password == CONTRASENA:
            mensaje = "✅ Login correcto"
        else:
            mensaje = "❌ Usuario o contraseña incorrectos"

    return render_template("index.html", mensaje=mensaje)

if __name__ == "__main__":
    app.run(debug=True)

