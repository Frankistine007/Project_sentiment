import sys
import os

# Add project root directory to Python path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
src_path = os.path.join(project_root, "src")

sys.path.append(project_root)
sys.path.append(src_path)

import streamlit as st
import pandas as pd

# ✅ Import AFTER paths are added
from analyzer import load_sentiment_model, process_row



# Load model once
@st.cache_resource
def load_model():
    return load_sentiment_model()

model = load_model()

st.set_page_config(page_title="Review Consistency Analyzer", layout="wide")

st.title("⭐ Review Consistency Analyzer")
st.write("Check if the star rating matches the sentiment of the written review.")

tabs = st.tabs(["🔍 Analyze Single Review", "📂 Analyze CSV File"])


# ---------------------------------------------------------------
# TAB 1: SINGLE REVIEW ANALYSIS
# ---------------------------------------------------------------
with tabs[0]:
    st.header("Analyze a Single Review")

    rating = st.slider("Star Rating", 1, 5, 5)
    text = st.text_area("Write the review text:", height=150)

    if st.button("Analyze Review"):
        if text.strip() == "":
            st.error("Please write a review first!")
        else:
            score, label, category, cat_id = process_row(rating, text, model)

            st.subheader("📌 Results")
            st.write(f"**Sentiment Score:** {score}")
            st.write(f"**Text Sentiment:** {label}")
            st.write(f"**Final Category:** `{category}`")


# ---------------------------------------------------------------
# TAB 2: CSV UPLOAD + BULK PROCESS
# ---------------------------------------------------------------
with tabs[1]:
    st.header("Analyze Reviews from a CSV File")

    uploaded = st.file_uploader("Upload CSV", type=["csv"])

    if uploaded:
        df = pd.read_csv(uploaded)

        if "Rating" not in df.columns or "Feedback_Text" not in df.columns:
            st.error("CSV must contain 'Rating' and 'Feedback_Text' columns")
        else:
            st.success("CSV loaded successfully!")

            if st.button("Process Entire CSV"):
                results = []

                for i, row in df.iterrows():
                    stars = int(row["Rating"])
                    text = str(row["Feedback_Text"])

                    score, label, category, cat_id = process_row(stars, text, model)

                    results.append({
                        "Rating": stars,
                        "Feedback_Text": text,
                        "Sentiment_Score": score,
                        "Sentiment_Label": label,
                        "Category": category,
                        "Category_ID": cat_id
                    })

                result_df = pd.DataFrame(results)
                st.dataframe(result_df, use_container_width=True)

                # Download processed CSV
                st.download_button(
                    label="⬇ Download Processed CSV",
                    data=result_df.to_csv(index=False),
                    file_name="processed_feedback.csv",
                    mime="text/csv"
                )

                st.success("CSV processed successfully!")
