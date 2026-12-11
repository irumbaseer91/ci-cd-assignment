
from flask import Flask, request, render_template

from calculator import (
    add,
    subtract,
    multiply,
    divide,
    square,
    square_root
)

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None
    selected_operation = "add"

    if request.method == "POST":
        try:
            a = float(request.form["a"])
            selected_operation = request.form["operation"]

            operations = {
                "add": lambda: add(a, float(request.form["b"])),
                "subtract": lambda: subtract(a, float(request.form["b"])),
                "multiply": lambda: multiply(a, float(request.form["b"])),
                "divide": lambda: divide(a, float(request.form["b"])),
                "square": lambda: square(a),
                "square_root": lambda: square_root(a)
            }

            result = operations[selected_operation]()

        except ValueError as exc:
            if "square root" in str(exc):
                error = str(exc)
            else:
                error = "Invalid input or division by zero."

        except KeyError:
            error = "Invalid input or operation."

    return render_template(
        "index.html",
        result=result,
        error=error,
        selected_operation=selected_operation
    )


if __name__ == "__main__":
    app.run(debug=True)
