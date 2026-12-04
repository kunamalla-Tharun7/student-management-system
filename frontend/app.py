
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

# Application title
st.title("Student Management System")
st.write("Welcome to Student Management System")

# Sidebar navigation
menu = st.sidebar.selectbox(
    "Navigation",
    ["All Students","Get student details","Add Student", "Update Student","Delete Student"]
)

# --------------------------------
# 1. ALL STUDENTS
# --------------------------------

if menu == "All Students":

    st.header("All Students")

    if st.button("View All Students"):

        try:
            response = requests.get(f"{API_URL}/students")

            if response.status_code == 200:

                students = response.json()

                if students:
                    st.dataframe(students)
                else:
                    st.info("No students found")

            else:
                st.error("Unable to fetch students")

        except requests.exceptions.RequestException:
            st.error("Backend connection failed. Is FastAPI running?")


# --------------------------------
# 2. ADD STUDENT
# --------------------------------

elif menu == "Add Student":

    st.header("Add New Student")

    with st.form("add_student_form"):

        name = st.text_input("Student Name")

        age = st.number_input(
            "Age",
            min_value=16,
            max_value=100,
            step=1
        )

        email = st.text_input("Email")

        branch = st.text_input("Branch")

        submitted = st.form_submit_button("Add Student")

        if submitted:

            student_data = {
                "name": name,
                "age": age,
                "email": email,
                "branch": branch
            }

            try:
                response = requests.post(
                    f"{API_URL}/students",
                    json=student_data
                )

                if response.status_code == 200:
                    st.success("Student added successfully!")
                    st.json(response.json())

                else:
                    st.error(f"Failed to add student: {response.text}")

            except requests.exceptions.RequestException:
                st.error("Backend connection failed. Is FastAPI running?")


# --------------------------------
# 3. UPDATE STUDENT
# --------------------------------

elif menu == "Update Student":

    st.header("Update Student Details")

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        step=1,
        key="update_student_id"
    )

    if st.button("Get Student Details", key="get_update_student"):

        try:
            response = requests.get(
                f"{API_URL}/students/{student_id}"
            )

            if response.status_code == 200:

                student = response.json()

                # Store student details in session state
                st.session_state["student_to_update"] = student

                st.success("Student found!")

            elif response.status_code == 404:
                st.error("Student not found")
                st.session_state.pop("student_to_update", None)

            else:
                st.error(response.text)

        except requests.exceptions.RequestException:
            st.error("Backend connection failed")

    # Display update form after fetching student
    if "student_to_update" in st.session_state:

        student = st.session_state["student_to_update"]

        st.subheader("Edit Student Information")

        with st.form("update_student_form"):

            name = st.text_input(
                "Student Name",
                value=student["name"]
            )

            age = st.number_input(
                "Age",
                min_value=16,
                max_value=100,
                value=int(student["age"])
            )

            email = st.text_input(
                "Email",
                value=student["email"]
            )

            branch = st.text_input(
                "Branch",
                value=student["branch"]
            )

            submitted = st.form_submit_button("Update Student")

            if submitted:

                updated_data = {
                    "name": name,
                    "age": age,
                    "email": email,
                    "branch": branch
                }

                try:
                    response = requests.put(
                        f"{API_URL}/students/{student['id']}",
                        json=updated_data
                    )

                    if response.status_code == 200:

                        st.success("Student updated successfully!")

                        st.json(response.json())

                        st.session_state.pop("student_to_update", None)

                    else:
                        st.error(f"Update failed: {response.text}")

                except requests.exceptions.RequestException:
                    st.error("Backend connection failed")



# --------------------------------
# 4. DELETE STUDENT
# --------------------------------

elif menu == "Delete Student":

    st.header("Delete Student")

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        step=1
    )

    if st.button("Delete Student"):

        try:
            response = requests.delete(
                f"{API_URL}/students/{student_id}"
            )

            if response.status_code == 200:
                st.success("Student deleted successfully!")

                st.json(response.json())

            elif response.status_code == 404:
                st.error("Student not found")

            else:
                st.error(f"Unable to delete student: {response.text}")

        except requests.exceptions.RequestException:
            st.error("Backend connection failed. Is FastAPI running?")



# --------------------------------
# GET SINGLE STUDENT
# --------------------------------

elif menu == "Get student details":

    st.header("Get Student Details")

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        step=1
    )

    if st.button("Search Student"):

        try:
            response = requests.get(
                f"{API_URL}/students/{student_id}"
            )

            if response.status_code == 200:

                student = response.json()

                st.success("Student found!")

                st.write("Student ID:", student["id"])
                st.write("Name:", student["name"])
                st.write("Age:", student["age"])
                st.write("Email:", student["email"])
                st.write("Branch:", student["branch"])

            elif response.status_code == 404:
                st.error("Student not found")

            else:
                st.error(f"Error: {response.text}")

        except requests.exceptions.RequestException:
            st.error("Backend connection failed. Is FastAPI running?")
