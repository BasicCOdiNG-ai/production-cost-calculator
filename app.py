
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None

    if request.method == "POST":
        try:
            product_name = request.form["product_name"]
            quantity = int(request.form["quantity"])
            material_cost = float(request.form["material_cost"])
            labor_cost = float(request.form["labor_cost"])
            selling_price = float(request.form["selling_price"])

            if quantity <= 0:
                error = "Quantity must be greater than zero."

            elif min(material_cost, labor_cost, selling_price) < 0:
                error = "Costs and selling price cannot be negative."

            else:
                total_cost = material_cost + labor_cost
                revenue = quantity * selling_price
                profit = revenue - total_cost

                result = {
                    "product_name": product_name,
                    "quantity": quantity,
                    "total_cost": total_cost,
                    "revenue": revenue,
                    "profit": profit
                }

        except ValueError:
            error = "Please enter valid numbers in all fields."

    return render_template(
        "index.html",
        result=result,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
