import streamlit as st
import pandas as pd

# PAGE SETUP

st.set_page_config(
    page_title="Smart Campus Tracker",
    layout="wide"
)

# TITLE

st.title("🏫 Smart Campus: Live Resource & Issue Tracker")

st.markdown("---")

# SESSION STORAGE

if "issues" not in st.session_state:
    st.session_state.issues = []

# SIDEBAR MENU

menu = st.sidebar.selectbox(
    "Select Menu",
    [
        "Home",
        "Report Issue",
        "Track Resources",
        "View Issues"
    ]
)

# HOME PAGE

if menu == "Home":

    st.header("Welcome to Smart Campus System")

    st.write("""
    This project helps students and staff to:
    
    - Report campus issues
    - Track resources
    - Manage complaints
    - Improve campus facilities
    """)

# REPORT ISSUE PAGE

elif menu == "Report Issue":

    st.header("📢 Report Campus Issue")

    student_name = st.text_input("Student Name")

    location = st.text_input("Location")

    issue_type = st.selectbox(
        "Issue Type",
        [
            "WiFi Problem",
            "Projector Issue",
            "Broken Chair",
            "Computer Not Working",
            "Electricity Problem"
        ]
    )

    description = st.text_area("Issue Description")

    if st.button("Submit Issue"):

        issue = {
            "Student Name": student_name,
            "Location": location,
            "Issue Type": issue_type,
            "Description": description,
            "Status": "Pending"
        }

        st.session_state.issues.append(issue)

        st.success("Issue Submitted Successfully!")

# TRACK RESOURCES PAGE

elif menu == "Track Resources":

    st.header("💻 Campus Resource Tracker")

    resource_data = pd.DataFrame({

        "Resource": [
            "Computer Lab 1",
            "Computer Lab 2",
            "Library Hall",
            "Study Room A",
            "Projector Room"
        ],

        "Status": [
            "Available",
            "Occupied",
            "Available",
            "Occupied",
            "Available"
        ]
    })

    st.table(resource_data)

# VIEW ISSUES PAGE

elif menu == "View Issues":

    st.header("📋 Reported Issues")

    if len(st.session_state.issues) == 0:

        st.warning("No Issues Reported Yet")

    else:

        df = pd.DataFrame(st.session_state.issues)

        st.dataframe(df)

        st.subheader("Resolve Issue")

        issue_index = st.number_input(
            "Enter Issue Index",
            min_value=0,
            max_value=len(st.session_state.issues)-1,
            step=1
        )

        if st.button("Mark as Resolved"):

            st.session_state.issues[issue_index]["Status"] = "Resolved"

            st.success("Issue Resolved Successfully!")
