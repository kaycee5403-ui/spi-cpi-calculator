grade_to_points = {
    "O": 10,
    "A": 10,
    "B+": 9,
    "B": 8,
    "C+": 7,
    "C": 6,
    "D+": 5,
    "D": 4,
    "F": 0
}


def calculate_spi(courses):
    """
    SPI = sum(ci * gi) / sum(ci)
    """

    total_weighted_points = 0
    total_credits = 0

    for course in courses:

        grade = course["grade"]

        # Ignore S and X grades
        if grade in ["S", "X"]:
            continue

        credits = float(course["credits"])
        grade_points = grade_to_points[grade]

        total_weighted_points += credits * grade_points
        total_credits += credits

    if total_credits == 0:
        return 0

    return total_weighted_points / total_credits


def calculate_cpi(
    previous_cpi,
    previous_credits,
    current_spi,
    current_sem_credits
):
    """
    CPI = cumulative weighted average
    """

    total_previous_points = previous_cpi * previous_credits
    current_points = current_spi * current_sem_credits

    total_points = total_previous_points + current_points

    total_credits = previous_credits + current_sem_credits

    if total_credits == 0:
        return 0

    return total_points / total_credits


def required_grade_for_target_spi(courses, target_spi):
    """
    Predict minimum grade needed in remaining subjects
    """

    known_points = 0
    known_credits = 0

    unknown_courses = []

    for course in courses:

        credits = float(course["credits"])

        if course["grade"] == "":
            unknown_courses.append(course)
        else:
            gp = grade_to_points[course["grade"]]
            known_points += credits * gp

        known_credits += credits

    predictions = []

    for course in unknown_courses:

        credits = float(course["credits"])

        found = None

        for grade, points in grade_to_points.items():

            predicted_total = known_points + (credits * points)

            predicted_spi = predicted_total / known_credits

            if predicted_spi >= target_spi:
                found = grade
                break

        if found is None:
            found = "Not Possible"

        predictions.append({
            "course": course["name"],
            "required_grade": found
        })

    return {
        "target_spi": target_spi,
        "predictions": predictions
    }