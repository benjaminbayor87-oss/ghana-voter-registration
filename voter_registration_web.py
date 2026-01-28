import streamlit as st
import sqlite3

# ================================
# GHANA VOTER REGISTRATION SYSTEM
# ================================

st.set_page_config(
    page_title="Ghana Voter Registration",
    layout="centered"
)

# ---------- DATABASE FUNCTIONS ----------
def get_db():
    return sqlite3.connect("voters.db")

def create_table():
    conn = get_db()
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS voters (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            nationality TEXT NOT NULL,
            sound_minded TEXT NOT NULL,
            id_number TEXT UNIQUE NOT NULL
        )
    """)
    conn.commit()
    conn.close()

create_table()

# ---------- APP UI ----------
st.title("🇬🇭 Ghana Voter Registration Web App")
st.write("Please fill the form below to register")

name = st.text_input("Full name")

age = st.number_input(
    "Age",
    min_value=0,
    max_value=120,
    step=1
)

nationality = st.selectbox(
    "Are you Ghanaian?",
    ["Select an option", "Yes", "No"]
)

sound_minded = st.radio(
    "Is the person sound-minded?",
    ["Yes", "No"]
)

has_id = st.radio(
    "Do you have a valid national ID?",
    ["Yes", "No"]
)

id_number = ""
if has_id == "Yes":
    id_number = st.text_input("Enter your 10-digit ID number")

# ---------- SUBMIT ----------
if st.button("Submit Registration"):

    if name.strip() == "":
        st.error("Full name is required.")

    elif age < 18:
        st.error("Registration failed. You must be at least 18 years old.")

    elif nationality != "Yes":
        st.error("Registration failed. Only Ghanaians can register.")

    elif sound_minded != "Yes":
        st.error("Registration failed. Person must be sound-minded.")

    elif has_id != "Yes":
        st.error("Registration failed. A valid national ID is required.")

    elif not id_number.isdigit() or len(id_number) != 10:
        st.error("Invalid ID number. ID must be exactly 10 digits.")

    else:
        try:
            conn = get_db()
            c = conn.cursor()
            c.execute(
                """
                INSERT INTO voters (name, age, nationality, sound_minded, id_number)
                VALUES (?, ?, ?, ?, ?)
                """,
                (name, age, nationality, sound_minded, id_number)
            )
            conn.commit()
            conn.close()

            st.success("✅ Registration completed successfully!")

            st.subheader("Registration Summary")
            st.write(f"**Name:** {name}")
            st.write(f"**Age:** {age}")
            st.write("**Nationality:** Ghanaian")
            st.write(f"**Sound-minded:** {sound_minded}")
            st.write(f"**ID Number:** {id_number}")

        except sqlite3.IntegrityError:
            st.error("❌ This ID number has already been registered.")

# ---------- FOOTER ----------
st.write("---")
st.caption("© 2026 Ghana Voter Registration Demo App")
