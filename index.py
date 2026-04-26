from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("ejercicio1.html", mensaje="")

if __name__ == "__main__":
    app.run(debug=True)