import streamlit as st
from agent import run_agent

# PAGE SETTINGS
st.set_page_config(
    page_title="Fitness Study Balance Agent",
    page_icon="💪",
    layout="wide"
)

# SIDEBAR
st.sidebar.title("💪 Agent Menu")

st.sidebar.info("""
### Features

✅ BMI Calculator
✅ Water Intake Calculator
✅ Sleep Recommendation
✅ Smart Study Planner
✅ Workout Suggestion
""")

# GYM IMAGE
st.image("assets/gym.jpg", use_container_width=True)

# TITLE
st.title("💪 Fitness Study Balance Agent")
st.markdown("### Balance Your Fitness and Study Life")
st.markdown("---")

# TOOL SELECTION
tool = st.selectbox(
    "Select Tool",
    [
        "🏋️ BMI",
        "💧 Water",
        "😴 Sleep",
        "📚 Study",
        "💪 Workout"
    ]
)

# BMI
if tool == "🏋️ BMI":

    user = st.text_input(
        "Enter Weight(kg), Height(cm)",
        "70,170"
    )

# WATER
elif tool == "💧 Water":

    user = st.text_input(
        "Enter Weight (kg)",
        "70"
    )

# SLEEP
elif tool == "😴 Sleep":

    user = st.text_input(
        "Enter Age",
        "22"
    )

# STUDY
elif tool == "📚 Study":

    user = st.text_input(
        "Enter Subject",
        "Artificial Intelligence"
    )

# WORKOUT
elif tool == "💪 Workout":

    user = st.selectbox(
        "Select Goal",
        [
            "weight loss",
            "muscle gain",
            "fitness"
        ]
    )

# RUN AGENT
if st.button("🚀 Run Agent"):

    try:
        # convert icon names to original names
        if tool == "🏋️ BMI":
            result = run_agent("BMI", user)

        elif tool == "💧 Water":
            result = run_agent("Water", user)

        elif tool == "😴 Sleep":
            result = run_agent("Sleep", user)

        elif tool == "📚 Study":
            result = run_agent("Study", user)

        elif tool == "💪 Workout":
            result = run_agent("Workout", user)

        st.success(result)

    except Exception as e:
        st.error(f"Error: {e}")

# FOOTER
st.markdown("---")

st.info(
    "💪 Discipline + 📚 Study = 🚀 Success"
)