from flask import Flask, render_template, request

from planners.meal_planner import generate_meal_plan
from planners.workout_planner import generate_workout_plan


def create_app() -> Flask:
    app = Flask(__name__)

    @app.route("/", methods=["GET", "POST"])
    def index():
        if request.method == "POST":
            profile = {
                "name": request.form.get("name", "").strip() or "Student",
                "age": int(request.form.get("age") or 20),
                "gender": request.form.get("gender") or "other",
                "goal": request.form.get("goal") or "general_fitness",
                "fitness_level": request.form.get("fitness_level") or "beginner",
                "budget_per_day": float(request.form.get("budget_per_day") or 8),
                "diet_preference": request.form.get("diet_preference") or "none",
                "cuisine": request.form.get("cuisine") or "any",
                "available_equipment": request.form.getlist("equipment"),
                "available_days": int(request.form.get("available_days") or 3),
                "time_per_session": int(request.form.get("time_per_session") or 30),
            }

            meal_plan = generate_meal_plan(profile)
            workout_plan = generate_workout_plan(profile)

            return render_template(
                "index.html",
                profile=profile,
                meal_plan=meal_plan,
                workout_plan=workout_plan,
            )

        return render_template("index.html", profile=None)

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)

