
import streamlit as st
import pandas as pd
import os

FILE_NAME = "applications.csv"

st.set_page_config(
    page_title="Internship Tracker",
    layout="wide"
)

st.title("Internship Application Tracker")
st.write("Track and manage your internship applications.")

# Load existing applications
if os.path.exists(FILE_NAME):
    df = pd.read_csv(FILE_NAME)
    df["Deadline"] = pd.to_datetime(
        df["Deadline"], errors="coerce"
    ).dt.date
else:
    df = pd.DataFrame({
        "Company": pd.Series(dtype="str"),
        "Position": pd.Series(dtype="str"),
        "Deadline": pd.Series(dtype="object"),
        "Applied": pd.Series(dtype="bool"),
        "Heard Back": pd.Series(dtype="bool"),
        "Notes": pd.Series(dtype="str")
    })

# Editable spreadsheet
updated_df = st.data_editor(
    df,
    num_rows="dynamic",
    hide_index=True,
    use_container_width=True,
    column_config={
        "Company": st.column_config.TextColumn(
            "Company Name",
            required=True
        ),
        "Position": st.column_config.TextColumn(
            "Position"
        ),
        "Deadline": st.column_config.DateColumn(
            "Application Deadline",
            format="MM/DD/YYYY"
        ),
        "Applied": st.column_config.CheckboxColumn(
            "Applied",
            default=False
        ),
        "Heard Back": st.column_config.CheckboxColumn(
            "Heard Back",
            default=False
        ),
        "Notes": st.column_config.TextColumn(
            "Notes"
        )
    }
)

# Save applications
if st.button("Save Applications"):
    updated_df.to_csv(FILE_NAME, index=False)
    st.success("Applications saved successfully!")

# Application statistics
st.subheader("Application Summary")

col1, col2, col3, col4 = st.columns(4)

total = len(updated_df)
applied = int(updated_df["Applied"].sum())
responses = int(updated_df["Heard Back"].sum())

col1.metric("Total Opportunities", total)
col2.metric("Applications Submitted", applied)
col3.metric("Responses Received", responses)
col4.metric("Not Yet Applied", total - applied)
