import streamlit as st
import joblib
import pandas as pd
import matplotlib.pyplot as plt
from utils import encode_input

# Load model
model = joblib.load("model.pkl")

st.set_page_config(page_title="Fitness Freak", page_icon="🏋️")

# -------- FRONT PAGE --------
if "page" not in st.session_state:
    st.session_state.page = "home"

if st.session_state.page == "home":
    st.markdown("<h1 style='text-align:center;'>🏋️ Fitness Freak</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align:center;'>Calories Burn Prediction System</h3>", unsafe_allow_html=True)

    if st.button("🚀 Start"):
        st.session_state.page = "app"

# -------- MAIN APP --------
elif st.session_state.page == "app":

    st.title("Calories Burn Prediction")

    # Accuracy (update value after training)
    st.info("📊 Model Accuracy: 0.87")

    st.markdown("### Enter Your Details")

    col1, col2 = st.columns(2)

    with col1:
        age = st.text_input("Age", placeholder="Enter age")
        gender = st.selectbox("Gender", ["Select Gender", "Male", "Female"])

    with col2:
        heart_rate = st.text_input("Heart Rate", placeholder="Enter heart rate")
        workout_type = st.selectbox(
            "Workout Type",
            ["Select Workout", "Gym", "Yoga", "Cycling", "Swimming"]
        )

    mood = st.selectbox("Mood", ["Select Mood", "Happy", "Neutral", "Sad"])

    st.markdown("---")

    # Prediction
    if st.button("🔥 Predict Calories"):
        try:
            if gender.startswith("Select") or workout_type.startswith("Select") or mood.startswith("Select"):
                st.error("❌ Please select all dropdown options")
            else:
                age = int(age)
                heart_rate = int(heart_rate)

                data = encode_input(age, gender, heart_rate, workout_type, mood)
                prediction = model.predict([data])[0]

                st.success(f"🔥 Estimated Calories Burned: {prediction:.2f} kcal")

                # Fitness tips
                if prediction < 200:
                    st.warning("⚠ Try increasing workout intensity")
                elif prediction < 400:
                    st.info("👍 Good, maintain consistency")
                else:
                    st.success("💪 Excellent workout! Keep it up!")

        except:
            st.error("❌ Enter valid numbers")

    # Reset button
    if st.button("🔄 Reset"):
        st.rerun()

    # -------- LINE GRAPH --------
    st.markdown("---")
    st.subheader("📈 Heart Rate vs Calories (Line Graph)")

    df = pd.read_csv("fitness_tracker.csv")

    # Sort for smooth line
    df = df.sort_values(by="heart_rate_avg")

    plt.style.use("ggplot")
    fig, ax = plt.subplots()

    # 🔵 Line (blue)
    ax.plot(df["heart_rate_avg"], df["calories_burned"], color="blue", linewidth=2)

# 🔴 Points (red)
    ax.scatter(df["heart_rate_avg"], df["calories_burned"], color="red")
 
    ax.set_title("Heart Rate vs Calories Burned")
    ax.set_xlabel("Heart Rate")
    ax.set_ylabel("Calories Burned")

    # Clean look
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    st.pyplot(fig)

    # Back button
    if st.button("⬅ Back"):
        st.session_state.page = "home"