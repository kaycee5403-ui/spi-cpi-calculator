from flask import Flask, render_template, request, jsonify
from utils.calculator import (
    calculate_spi,
    calculate_cpi,
    required_grade_for_target_spi,
    grade_to_points
)

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/calculate_spi", methods=["POST"])
def spi():
    data = request.json

    courses = data["courses"]

    spi_value = calculate_spi(courses)

    return jsonify({
        "spi": round(spi_value, 2)
    })


@app.route("/calculate_cpi", methods=["POST"])
def cpi():
    data = request.json

    previous_credits = float(data["previous_credits"])
    previous_cpi = float(data["previous_cpi"])

    current_courses = data["courses"]

    current_spi = calculate_spi(current_courses)

    current_sem_credits = sum(
        course["credits"] for course in current_courses
    )

    final_cpi = calculate_cpi(
        previous_cpi,
        previous_credits,
        current_spi,
        current_sem_credits
    )

    return jsonify({
        "current_spi": round(current_spi, 2),
        "new_cpi": round(final_cpi, 2)
    })


@app.route("/predict_grade", methods=["POST"])
def predict_grade():
    data = request.json

    courses = data["courses"]
    target_spi = float(data["target_spi"])

    prediction = required_grade_for_target_spi(
        courses,
        target_spi
    )

    return jsonify(prediction)


if __name__ == "__main__":
    app.run(debug=True)