
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        # Get information from the HTML form
        product_name = request.form["product_name"]
        quantity = int(request.form["quantity"])
        material_cost = float(request.form["material_cost"])
        labor_cost = float(request.form["labor_cost"])
        selling_price = float(request.form["selling_price"])

        # Calculate production expenses
        total_cost = material_cost + labor_cost

        # Calculate total revenue
        revenue = quantity * selling_price

        # Calculate estimated profit
        profit = revenue - total_cost

        # Store the results
        result = {
            "product_name": product_name,
            "quantity": quantity,
            "total_cost": total_cost,
            "revenue": revenue,
            "profit": profit
        }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
