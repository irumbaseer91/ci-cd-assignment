
from flask import Flask, request, render_template_string

from calculator import add, subtract, multiply, divide

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Python Calculator</title>
</head>
<body>
    <h1>Python Calculator</h1>

    <form method="POST">
        <input type="number" step="any"
               name="a" placeholder="First number" required>

        <select name="operation">
            <option value="add">Addition (+)</option>
            <option value="subtract">Subtraction (-)</option>
            <option value="multiply">Multiplication (*)</option>
            <option value="divide">Division (/)</option>
        </select>

        <input type="number" step="any"
               name="b" placeholder="Second number" required>

        <button type="submit">Calculate</button>
    </form>

    {% if result is not none %}
        <h2>Result: {{ result }}</h2>
    {% endif %}

    {% if error %}
        <h2>Error: {{ error }}</h2>
    {% endif %}
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None

    if request.method == "POST":
        try:
            a = float(request.form["a"])
            b = float(request.form["b"])
            operation = request.form["operation"]

            operations = {
                "add": add,
                "subtract": subtract,
                "multiply": multiply,
                "divide": divide
            }

            result = operations[operation](a, b)

        except (ValueError, KeyError):
            error = "Invalid input or division by zero."

    return render_template_string(
        HTML,
        result=result,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
