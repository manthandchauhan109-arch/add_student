import os
import streamlit as st
import pandas as pd

CSV_FILE = "student.csv"
COLUMNS = ["name", "address", "phone", "email"]


def load_students():
    """Load existing student records from CSV, or return an empty DataFrame."""
    if os.path.exists(CSV_FILE):
        return pd.read_csv(CSV_FILE, dtype={"phone": str})
    return pd.DataFrame(columns=COLUMNS)


# Read existing student data
student_df = load_students()

# Display a title and description
st.title("Add New Student")
st.write("Please fill out the form below to add a new student.")

# Create input fields for student data
student_name = st.text_input("Student Name")
student_address = st.text_area("Student Address")
student_email = st.text_input("Student Email")
student_phone = st.text_input("Student Phone Number")

# Check if the user has submitted the form
if st.button("Add Student"):
    # Check if the required fields are not empty
    if student_name.strip() and student_email.strip() and student_phone.strip():
        # Create a new student DataFrame
        new_student = pd.DataFrame({
            "name": [student_name.strip()],
            "address": [student_address.strip()],
            "phone": [student_phone.strip()],
            "email": [student_email.strip()],
        })

        # Concatenate the new student data with the existing DataFrame
        student_df = pd.concat([student_df, new_student], ignore_index=True)

        # Save the updated DataFrame back to the CSV file
        student_df.to_csv(CSV_FILE, index=False)

        # Show success message
        st.success("Student added successfully!")

        # Show the updated student list
        st.write(student_df)
    else:
        st.error("Please fill all required fields before submitting.")
