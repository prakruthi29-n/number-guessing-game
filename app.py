import streamlit as st
import random
import time

st.title("🎯 Advanced Number Guessing Game")
st.write("Includes: Difficulty Levels, Scoreboard, Timer, Confetti & Hints!")

# Difficulty levels
level = st.selectbox("🔐 Choose Difficulty:", ["Easy (1-20)", "Medium (1-50)", "Hard (1-100)"])

if level == "Easy (1-20)":
    max_num = 20
elif level == "Medium (1-50)":
    max_num = 50
else:
    max_num = 100

# Initialize session variables
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, max_num)
if "attempts" not in st.session_state:
    st.session_state.attempts = 0
if "start_time" not in st.session_state:
    st.session_state.start_time = time.time()
if "history" not in st.session_state:
    st.session_state.history = []
if "best_score" not in st.session_state:
    st.session_state.best_score = None

st.subheader(f"Guess a number between **1 and {max_num}**")

# Guess input
guess = st.number_input("Enter your guess:", min_value=1, max_value=max_num, step=1)

# Hint function
def get_hint(guess, number):
    diff = abs(guess - number)
    if diff == 0:
        return ""
    elif diff <= 3:
        return "🔥 Very close!"
    elif diff <= 7:
        return "🙂 Close!"
    elif diff <= 15:
        return "😕 Far!"
    else:
        return "❄ Very far!"

# Check button
if st.button("Check"):
    st.session_state.attempts += 1
    number = st.session_state.number
    
    if guess < number:
        st.warning("⬇ Too low!")
        st.info(get_hint(guess, number))
    elif guess > number:
        st.warning("⬆ Too high!")
        st.info(get_hint(guess, number))
    else:
        # Player wins
        total_time = round(time.time() - st.session_state.start_time, 2)
        st.success(f"🎉 Correct! You won in {st.session_state.attempts} attempts and {total_time} seconds!")
        st.balloons()  # confetti effect

        # Update scoreboard
        st.session_state.history.append({
            "Attempts": st.session_state.attempts,
            "Time (sec)": total_time,
            "Level": level
        })

        if st.session_state.best_score is None or st.session_state.attempts < st.session_state.best_score:
            st.session_state.best_score = st.session_state.attempts

        # Restart game button
        if st.button("Play Again"):
            st.session_state.number = random.randint(1, max_num)
            st.session_state.attempts = 0
            st.session_state.start_time = time.time()
            st.experimental_rerun()

# Scoreboard Section
st.subheader("🏆 Scoreboard")

if st.session_state.history:
    st.table(st.session_state.history)

if st.session_state.best_score:
    st.success(f"🥇 Best Score: {st.session_state.best_score} attempts")

