import streamlit as st
import pandas as pd
import mysql.connector
import plotly.express as px

# ---------------------------
# MySQL Connection
# ---------------------------
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",      # XAMPP default
        database="engineeringcollege"
    )

# ---------------------------
# Load Data
# ---------------------------
@st.cache_data
def load_data():
    conn = get_connection()

    query = """
    SELECT
        s.student_id,
        s.first_name,
        s.last_name,
        s.gender,
        s.email,
        s.phone,
        d.dept_name
    FROM students s
    JOIN departments d
        ON s.dept_id = d.dept_id
    """

    df = pd.read_sql(query, conn)
    conn.close()
    return df

df = load_data()

# ---------------------------
# Streamlit UI
# ---------------------------
st.set_page_config(
    page_title="Engineering College Dashboard",
    layout="wide"
)

st.title("🎓 Engineering College Analytics Dashboard")

# ---------------------------
# Sidebar Filters
# ---------------------------
st.sidebar.header("Filters")

dept_filter = st.sidebar.multiselect(
    "Department",
    options=df["dept_name"].unique(),
    default=df["dept_name"].unique()
)

gender_filter = st.sidebar.multiselect(
    "Gender",
    options=df["gender"].dropna().unique(),
    default=df["gender"].dropna().unique()
)

search_name = st.sidebar.text_input(
    "Search Student Name"
)

# ---------------------------
# Apply Filters
# ---------------------------
filtered_df = df[
    (df["dept_name"].isin(dept_filter)) &
    (df["gender"].isin(gender_filter))
]

if search_name:
    filtered_df = filtered_df[
        filtered_df["first_name"]
        .str.contains(search_name, case=False, na=False)
    ]

# ---------------------------
# Metrics
# ---------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Students", len(filtered_df))

with col2:
    st.metric(
        "Departments",
        filtered_df["dept_name"].nunique()
    )

with col3:
    st.metric(
        "Male/Female",
        len(filtered_df[filtered_df["gender"]=="Male"])
    )

# ---------------------------
# Student Table
# ---------------------------
st.subheader("Student Records")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# ---------------------------
# Department Wise Count
# ---------------------------
st.subheader("Students by Department")

dept_count = (
    filtered_df.groupby("dept_name")
    .size()
    .reset_index(name="Students")
)

fig1 = px.bar(
    dept_count,
    x="dept_name",
    y="Students",
    title="Department-wise Student Count"
)

st.plotly_chart(fig1, use_container_width=True)

# ---------------------------
# Gender Distribution
# ---------------------------
st.subheader("Gender Distribution")

gender_count = (
    filtered_df.groupby("gender")
    .size()
    .reset_index(name="Count")
)

fig2 = px.pie(
    gender_count,
    names="gender",
    values="Count",
    title="Gender Distribution"
)

st.plotly_chart(fig2, use_container_width=True)

# ---------------------------
# Download CSV
# ---------------------------
csv = filtered_df.to_csv(index=False)

st.download_button(
    label="📥 Download Filtered Data",
    data=csv,
    file_name="students.csv",
    mime="text/csv"
)