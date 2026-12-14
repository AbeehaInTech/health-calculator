from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        name = request.form.get("name", "Friend").strip() or "Friend"
        weight = float(request.form.get("weight", 60))
        study_hours = float(request.form.get("hours", 4))

        # Calculate daily water intake (liters & 250ml glasses)
        water_liters = round(weight * 0.033, 2)
        water_glasses = max(1, round((water_liters * 1000) / 250))

        # Calculate Pomodoro focus sessions (50 mins study + 10 mins break per hour)
        total_minutes = int(study_hours * 60)
        focus_sessions = max(1, round(total_minutes / 50))
        break_minutes = focus_sessions * 10

        result = {
            "name": name,
            "water_liters": water_liters,
            "water_glasses": water_glasses,
            "focus_sessions": focus_sessions,
            "break_minutes": break_minutes,
            "study_hours": study_hours
        }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)