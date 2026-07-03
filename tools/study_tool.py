def study_plan(subject):

    subject = subject.lower()

    hard = [
        "artificial intelligence",
        "operating system",
        "cyber security",
        "computer networks"
    ]

    medium = [
        "database",
        "oop",
        "software engineering"
    ]

    if subject in hard:
        return """
Difficulty: Hard

Study Time: 90 minutes

Break: 15 minutes
"""

    elif subject in medium:
        return """
Difficulty: Medium

Study Time: 60 minutes

Break: 10 minutes
"""

    else:
        return """
Difficulty: Easy

Study Time: 30 minutes

Break: 5 minutes
"""