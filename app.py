from flask import Flask, request

app = Flask(__name__)


def sumar(a, b):
    return a + b


@app.route("/")
def inicio():
    a = request.args.get("a", 2, type=int)
    b = request.args.get("b", 3, type=int)
    return f"Resultado: {sumar(a, b)}"


if __name__ == "__main__":
    app.run()