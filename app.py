from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/inscripcion", methods=["GET", "POST"])
def inscripcion():
    if request.method == "POST":
        nombre = request.form["nombre"]
        evento = request.form["evento"]
        return render_template("gracias.html", nombre=nombre, evento=evento)
    return render_template("inscripcion.html")

if __name__ == "__main__":
    app.run(debug=True)
    

