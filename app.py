import streamlit as st
import pandas as pd

# ------------------ FUNCTIONS ------------------

def get_grade(avg):
    if avg >= 80:
        return "A"
    elif avg >= 75:
        return "B"
    else:
        return "C"

def pass_fail(row, df):
    subjects = df.select_dtypes(include='number').columns.difference(['total', 'Average'])
    if (row[subjects] < 35).any():
        return "Fail"
    return "Pass"

def process(df):
    subjects = df.select_dtypes(include='number').columns.difference(['total', 'Average'])
    
    df['total'] = df[subjects].sum(axis=1)
    df['Average'] = df[subjects].mean(axis=1)
    df['Grade'] = df['Average'].apply(get_grade)
    df['Result'] = df.apply(lambda row: pass_fail(row, df), axis=1)
    
    return df

# ------------------ UI ------------------

st.set_page_config(page_title="Student Result Analyzer", layout="wide")

st.title("🎓 Student Result Analyzer")
st.write("Analyze student performance dynamically")

# Upload CSV
file = st.file_uploader("Upload Student Data (CSV)", type=["csv"])

if file:
    df = pd.read_csv(file)
    
    st.subheader("📊 Raw Data")
    st.dataframe(df)

    # Process data
    df = process(df)

    st.subheader("✅ Processed Data")
    st.dataframe(df)

    # Topper
    top_student = df.loc[df['total'].idxmax()]
    st.subheader("🏆 Top Student")
    st.write(top_student)

    # Top 3
    st.subheader("🔥 Top 3 Students")
    st.dataframe(df.sort_values(by='total', ascending=False).head(3))

    # Download
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button("📥 Download Result", csv, "result.csv", "text/csv")

else:
    st.info("👆 Upload a CSV file to get started")