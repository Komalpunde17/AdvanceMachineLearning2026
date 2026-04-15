def encode_input(age, gender, heart_rate, workout_type, mood):
    gender_map = {"Male": 0, "Female": 1}
    mood_map = {"Happy": 2, "Neutral": 1, "Sad": 0}
    workout_map = {"Gym": 0, "Yoga": 1, "Cycling": 2, "Swimming": 3}

    return [
        age,
        gender_map.get(gender, 0),
        heart_rate,
        workout_map.get(workout_type, 0),
        mood_map.get(mood, 1)
    ]