from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
     return render_template("index.html")

@app.route("/paginainicial")
def paginainicial():
     return render_template("paginainicial.html")

@app.route("/cadastrarnovoitem", methods=['POST'])
def cadastrarnovoitem():
     return render_template("cadastrarnovoitem.html")


if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0')