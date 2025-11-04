"""
🌐 Streamlit Tutorial — Demo 04: Streamlit Basics (10 minutes)
=============================================================
🎯 Goal:
Learn the fundamentals of building interactive web apps using Streamlit.

📘 Prerequisite:
Complete `03_simple_chatbot.py`

🏆 Learning Outcomes:
✅ Create a basic Streamlit app  
✅ Use interactive widgets (buttons, inputs, sliders)  
✅ Display text, data, and charts  
✅ Understand session state  
✅ Learn how to structure a web app

🕐 Estimated Time: 10 minutes
💡 Run this file using:
    streamlit run 04_streamlit_basics_demo.py
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

# -------------------------------------------------------------
# 🏗️ 1. Page Configuration
# -------------------------------------------------------------
st.set_page_config(
    page_title="🌐 Parthi -Streamlit Basics Tutorial",
    page_icon="🎓",
    layout="wide"
)

# -------------------------------------------------------------
# 🚀 Main App Function
# -------------------------------------------------------------
def main():
    """Streamlit tutorial demo app"""
    
    # ---------------------------------------------------------
    # 🧭 App Header
    # ---------------------------------------------------------
    st.title("🌐 Streamlit Basics Tutorial")
    st.markdown("Welcome! Let’s explore the core features of **Streamlit** step by step.")
    st.info("💡 Tip: Streamlit automatically reloads when you save the code — perfect for experimentation!")

    # ---------------------------------------------------------
    # 📝 1. Text and Markdown Display
    # ---------------------------------------------------------
    st.header("1️⃣ Displaying Text and Markdown")
    st.write("This is a simple text output using `st.write()`.")
    st.markdown("**Bold**, *italic*, and `inline code` are supported.")
    st.code("print('Hello, Streamlit!')", language="python")

    # ---------------------------------------------------------
    # 🎛️ 2. Interactive Widgets
    # ---------------------------------------------------------
    st.header("2️⃣ Using Interactive Widgets")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🧍‍♂️ Input Widgets")
        name = st.text_input("👋 What's your name?", "Learner")
        age = st.number_input("🎂 Your age:", min_value=0, max_value=120, value=25)
        temp = st.slider("🌡️ Creativity level", 0.0, 1.0, 0.5)
        color = st.selectbox("🎨 Favorite color", ["Red", "Green", "Blue", "Yellow"])

        st.write(f"Hello **{name}** 👋, aged **{age}**, who loves **{color}**!")
        st.caption(f"Slider value (for creativity): {temp}")

    with col2:
        st.subheader("🧩 Action Widgets")
        if st.button("✨ Click me"):
            st.success("You clicked the button! 🎉")

        if st.checkbox("🔐 Reveal secret message"):
            st.info("🚀 Streamlit makes web apps simple and fun!")

        choice = st.radio("Select a mode:", ["Learning", "Exploring", "Building"])
        st.write(f"Mode selected: **{choice}**")

    # ---------------------------------------------------------
    # 📊 3. Data Display and Charts
    # ---------------------------------------------------------
    st.header("3️⃣ Displaying Data and Charts")

    st.subheader("📋 Sample DataFrame")
    df = pd.DataFrame({
        "Name": ["Alice", "Bob", "Charlie", "Diana"],
        "Age": [25, 30, 35, 28],
        "City": ["New York", "London", "Tokyo", "Paris"]
    })
    st.dataframe(df)

    st.subheader("📈 Random Chart Example")
    chart_data = pd.DataFrame(np.random.randn(20, 3), columns=["A", "B", "C"])
    st.line_chart(chart_data)

    # ---------------------------------------------------------
    # 💾 4. Using Session State
    # ---------------------------------------------------------
    st.header("4️⃣ Working with Session State")

    if "counter" not in st.session_state:
        st.session_state.counter = 0

    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("➕ Increment"):
            st.session_state.counter += 1
    with col2:
        if st.button("➖ Decrement"):
            st.session_state.counter -= 1
    with col3:
        if st.button("🔄 Reset"):
            st.session_state.counter = 0

    st.metric("Current Counter Value", st.session_state.counter)

    # ---------------------------------------------------------
    # 🧭 Sidebar Information
    # ---------------------------------------------------------
    st.sidebar.header("📚 Tutorial Info")
    st.sidebar.markdown("""
    ### This Demo Covers:
    - 📝 Text, Markdown, and Code blocks  
    - 🎛️ Interactive widgets (inputs, buttons, sliders)  
    - 📊 Data display and visualization  
    - 💾 Session state management  
    - 🧭 Sidebar and layout  

    ### ⏭ Next Step:
    Proceed to **Demo 05: Streamlit Chatbot**
    """)

    show_metrics = st.sidebar.checkbox("Show Live Metrics", value=True)
    if show_metrics:
        st.sidebar.metric("🕒 Current Time", datetime.now().strftime("%H:%M:%S"))
        st.sidebar.metric("🎲 Random Number", np.random.randint(1, 100))

    # ---------------------------------------------------------
    # 🧾 Footer
    # ---------------------------------------------------------
    st.markdown("---")
    st.markdown("""
    ### 🏁 You’ve Learned:
    ✅ Basic Streamlit Components  
    ✅ Interactivity with Widgets  
    ✅ Data Visualization  
    ✅ Session State Usage  
    ✅ Layout and Sidebar

    🎯 **Next Demo:** Build your first AI Chatbot with Streamlit!  
    💖 Built with love by *Parthi*
    """)

# -------------------------------------------------------------
# ▶️ Run the App
# -------------------------------------------------------------
if __name__ == "__main__":
    main()
