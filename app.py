import streamlit as st
import pandas as pd
from datetime import date
import random

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="CodeRise AI", page_icon="🚀", layout="wide")

# -----------------------------
# CSS
# -----------------------------
st.markdown("""
<style>

.plan {
    background: rgba(0,123,255,0.15);
    padding: 20px;
    border-radius: 12px;
}

.card {
    background: #111827;
    color: #f9fafb;
    padding: 20px;
    border-radius: 12px;
    border-left: 5px solid #00C6FF;
}

.metric {
    background: linear-gradient(135deg,#007BFF,#00C6FF);
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    color: white;
}

div.stButton > button {
    background: linear-gradient(90deg,#007BFF,#00C6FF);
    color: white;
    height: 50px;
    font-size: 18px;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("🚀 CodeRise AI")
page = st.sidebar.radio("Navigate", ["Home", "Dashboard", "Growth Graph"])

# -----------------------------
# FUNCTION: DASHBOARD
# -----------------------------
def show_dashboard():
    try:
        data = pd.read_csv("user_data.csv")
        total = data["hours"].sum()
        avg = data["hours"].mean()

        if total < 10:
            status = "Beginner 🚶"
        elif total < 30:
            status = "Improving 📈"
        elif total < 60:
            status = "Consistent 🔥"
        else:
            status = "Placement Ready 🚀"
    except:
        total = avg = 0
        status = "No Data"

    st.markdown("## 📊 Your Dashboard")
    c1, c2, c3 = st.columns(3)

    c1.markdown(f"<div class='metric'>📚 Total Hours<br>{round(total,1)}</div>", unsafe_allow_html=True)
    c2.markdown(f"<div class='metric'>⚡ Avg Hours<br>{round(avg,1)}</div>", unsafe_allow_html=True)
    c3.markdown(f"<div class='metric'>🎯 Status<br>{status}</div>", unsafe_allow_html=True)

# -----------------------------
# FUNCTION: GRAPH
# -----------------------------
def show_graph():
    st.markdown("## 📈 Career Growth")

    try:
        data = pd.read_csv("user_data.csv")
        data["date"] = pd.to_datetime(data["date"])
        data = data.sort_values("date")
        data["growth"] = data["hours"].cumsum()

        st.line_chart(data.set_index("date")["growth"])
    except:
        st.warning("No data yet!")

# -----------------------------
# HOME
# -----------------------------
if page == "Home":

    st.markdown("""
    <div style='text-align:center;padding:25px;border-radius:15px;
    background: linear-gradient(90deg,#007BFF,#00C6FF);
    color:white;font-size:34px;font-weight:bold;'>
    🚀 CodeRise AI – Your Engineering Growth Companion
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        mood = st.selectbox("Mood", ["tired","motivated","stressed"])
        energy = st.selectbox("Energy", ["low","medium","high"])

    with col2:
        time = st.selectbox("Time Available", ["short","long"])
        goal = st.selectbox("Goal", ["placements","coding","semester","communication"])

    hours = st.slider("Hours studied today", 0, 10)
    confidence = st.slider("Confidence", 1, 5)

    if st.button("🚀 Generate Plan"):

        # AUTO SCROLL 🔥
        st.markdown("""
        <script>
        window.scrollTo({ top: document.body.scrollHeight, behavior: 'smooth' });
        </script>
        """, unsafe_allow_html=True)

        st.markdown("## 📅 Your Personalized Plan")

        coding_tasks = [
            "Solve LeetCode problem",
            "Solve GFG POTD",
            "Practice arrays/strings",
            "Revise old problems"
        ]

        aptitude_tasks = [
            "Practice aptitude (Percentages)",
            "Solve reasoning puzzles",
            "Practice Time & Work"
        ]

        health_tasks = [
            "Take a walk 🚶",
            "Stretch your body 💪",
            "Drink water 💧"
        ]

        if mood == "tired":
            plan = f"""
😌 Easy Plan  
- {random.choice(coding_tasks)}  
- Revise 1 subject  
- {random.choice(aptitude_tasks)}  
- {random.choice(health_tasks)}  
"""
        elif mood == "motivated":
            plan = f"""
🔥 High Performance Plan  
- Solve 2 coding problems  
- {random.choice(aptitude_tasks)}  
- Work on project  
- Mock interview  
"""
        else:
            plan = f"""
🧘 Recovery Plan  
- {random.choice(coding_tasks)}  
- Light revision  
- {random.choice(health_tasks)}  
"""

        st.markdown(f"<div class='plan'>{plan}</div>", unsafe_allow_html=True)

        # Recommendation
        rec = "Consistency is the key 🔥 Keep going!"
        st.markdown("### 📌 Recommendation")
        st.markdown(f"<div class='card'>{rec}</div>", unsafe_allow_html=True)

        # SAVE DATA
        new_data = pd.DataFrame([[date.today(), hours, confidence]],
                                columns=["date","hours","confidence"])

        try:
            old = pd.read_csv("user_data.csv")
            data = pd.concat([old, new_data])
        except:
            data = new_data

        data.to_csv("user_data.csv", index=False)

        # SHOW DASHBOARD + GRAPH HERE 🔥
        show_dashboard()
        show_graph()

# -----------------------------
# SEPARATE PAGES
# -----------------------------
elif page == "Dashboard":
    show_dashboard()

elif page == "Growth Graph":
    show_graph()

# -----------------------------
# FOOTER
# -----------------------------
st.markdown("---")
st.info("💡 Success = Consistency + Patience + Hard Work")