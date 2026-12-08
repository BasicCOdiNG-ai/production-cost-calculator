
from flask import Flask, render_template, request
import math

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    break_even_result = None
    error = None

    if request.method == "POST":
        calculator_type = request.form.get("calculator_type", "profit")

        try:
            if calculator_type == "break_even":
                fixed_cost = float(request.form["fixed_cost"])
                variable_cost = float(request.form["variable_cost"])
                selling_price = float(request.form["break_even_selling_price"])

                contribution = selling_price - variable_cost

                if fixed_cost < 0 or variable_cost < 0 or selling_price < 0:
                    error = "Please enter positive amounts."

                elif contribution <= 0:
                    error = "Selling price must be higher than variable cost."

                else:
                    exact_units = fixed_cost / contribution

                    break_even_result = {
                        "units": math.ceil(exact_units),
                        "exact_units": round(exact_units, 2),
                        "fixed_cost": fixed_cost,
                        "contribution": contribution
                    }

            else:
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
        break_even_result=break_even_result,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)

