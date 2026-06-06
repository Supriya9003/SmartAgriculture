import streamlit as st
import sqlite3
import pandas as pd

from disease import detect_disease
from fertilizer import recommend_fertilizer
from irrigation import irrigation_status

# Title
st.title("🌱 Smart Agriculture System")

# Sidebar
option = st.sidebar.selectbox(
    "Select Module",
    ["Disease Detection", "Fertilizer Recommendation", "Smart Irrigation"]
)

# Disease Detection
if option == "Disease Detection":

    st.header("Disease Detection")

    uploaded_file = st.file_uploader(
        "Upload Leaf Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        result = detect_disease(uploaded_file)

        conn = sqlite3.connect("agriculture.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO records(module, result) VALUES (?, ?)",
            ("Disease Detection", result)
        )

        conn.commit()
        conn.close()

        st.success("Disease: " + result)


# Fertilizer Recommendation
elif option == "Fertilizer Recommendation":

    st.header("Fertilizer Recommendation")

    n = st.number_input("Nitrogen", min_value=0)
    p = st.number_input("Phosphorus", min_value=0)
    k = st.number_input("Potassium", min_value=0)

    if st.button("Recommend"):

        result = recommend_fertilizer(n, p, k)

        conn = sqlite3.connect("agriculture.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO records(module, result) VALUES (?, ?)",
            ("Fertilizer Recommendation", result)
        )

        conn.commit()
        conn.close()

        st.success("Recommended Fertilizer: " + result)


# Smart Irrigation
elif option == "Smart Irrigation":

    st.header("Smart Irrigation")

    moisture = st.number_input(
        "Enter Soil Moisture (%)",
        min_value=0.0,
        max_value=100.0,
        value=50.0
    )

    if st.button("Check"):

        result = irrigation_status(moisture)

        conn = sqlite3.connect("agriculture.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO records(module, result) VALUES (?, ?)",
            ("Smart Irrigation", result)
        )

        conn.commit()
        conn.close()

        st.success("Irrigation Status: " + result)


# Show Records
st.header("Stored Records")

conn = sqlite3.connect("agriculture.db")

df = pd.read_sql_query(
    "SELECT * FROM records",
    conn
)

st.dataframe(df)

conn.close()

