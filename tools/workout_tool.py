def workout(goal):

    goal = goal.lower()

    if goal == "weight loss":
        return """
30 min running
20 min cycling
15 min walking
"""

    elif goal == "muscle gain":
        return """
Pushups
Squats
Pullups
Weight training
"""

    else:
        return """
Stretching
Walking
Yoga
"""