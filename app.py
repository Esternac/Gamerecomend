from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        usuario = request.form["usuario"]
        password = request.form["password"]

        conexion = sqlite3.connect("usuarios.db")
        cursor = conexion.cursor()

        cursor.execute(
        "SELECT * FROM usuarios WHERE usuario=? AND password=?",
        (usuario,password))

        user = cursor.fetchone()

        conexion.close()

        if user:
            return redirect("/juegos")
        else:
            return "Usuario o contraseña incorrectos"

    return render_template("login.html")



@app.route("/registro", methods=["GET", "POST"])
def registro():

    if request.method == "POST":

        nombre = request.form["nombre"]
        correo = request.form["correo"]
        usuario = request.form["usuario"]
        password = request.form["password"]

        conexion = sqlite3.connect("usuarios.db")
        cursor = conexion.cursor()

        cursor.execute(
            "INSERT INTO usuarios (nombre,correo,usuario,password) VALUES (?,?,?,?)",
            (nombre, correo, usuario, password)
        )

        conexion.commit()
        conexion.close()

        return redirect("/login")

    return render_template("registro.html")

# NUEVA RUTA: recuperar contraseña
@app.route("/recuperar", methods=["GET","POST"])
def recuperar():

    if request.method == "POST":

        correo = request.form["correo"]
        password = request.form["password"]

        conexion = sqlite3.connect("usuarios.db")
        cursor = conexion.cursor()

        cursor.execute(
        "UPDATE usuarios SET password=? WHERE correo=?",
        (password,correo))

        conexion.commit()
        conexion.close()

        return redirect("/login")
    

    return render_template("recuperar.html")
    
@app.route("/juegos")
def juegos():
    return render_template("juego.html")


    

if __name__ == "__main__":
    app.run(debug=True)