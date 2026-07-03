from tools.bmi_tool import calculate_bmi
from tools.water_tool import water_intake
from tools.sleep_tool import sleep_recommendation
from tools.study_tool import study_plan
from tools.workout_tool import workout


def run_agent(tool, data):

    if tool == "BMI":
        weight, height = map(float, data.split(","))
        return calculate_bmi(weight, height)

    elif tool == "Water":
        return water_intake(float(data))

    elif tool == "Sleep":
        return sleep_recommendation(int(data))

    elif tool == "Study":
        return study_plan(data)

    elif tool == "Workout":
        return workout(data)