import streamlit as st
import json
import os
from src.marketing_crew import run_professional_ads_automation, load_and_format_json

st.set_page_config(page_title="Product Marketing AI", layout="wide")

st.title("🚀 Professional Product Marketing AI")
st.markdown("""
This tool leverages AI agents to perform a comprehensive analysis of a product and generate a complete marketing strategy.
Enter a product URL to begin.
""")

# --- Sidebar for Inputs ---
with st.sidebar:
    st.header("Campaign Configuration")
    product_url = st.text_input("Enter Product URL", "https://www.amazon.ca/QWORK-Sterile-Glass-Plates-Thicken/dp/B08TR6ZXT5/")
    target_platforms = st.multiselect("Target Platforms", ["amazon.com", "walmart.com"], default=["amazon.com"])
    competitor_count = st.slider("Number of Competitors to Analyze", 1, 10, 5)
    ad_concept_count = st.slider("Number of Ad Concepts to Generate", 1, 10, 4)

    if st.button("Start Analysis", use_container_width=True):
        st.session_state.run_analysis = True
        st.session_state.results = None # Clear previous results

# --- Main Content Area ---
if 'run_analysis' not in st.session_state:
    st.session_state.run_analysis = False

if st.session_state.run_analysis:
    with st.spinner("AI agents are at work... This may take a few minutes."):
        try:
            run_professional_ads_automation(
                product_url=product_url,
                target_platforms=target_platforms,
                competitor_count=competitor_count,
                ad_concept_count=ad_concept_count,
            )
            st.session_state.results = "Analysis complete. See results below."
            st.success("Analysis complete!")
        except Exception as e:
            st.error(f"An error occurred: {e}")
            st.session_state.results = None
    st.session_state.run_analysis = False # Reset the flag

# --- Displaying Results ---
st.header("Analysis Results")

output_files = {
    "Market Intelligence": "ai-ads-output/market_intelligence.json",
    "Creative Strategy": "ai-ads-output/creative_strategy.json",
    "Competitive Analysis": "ai-ads-output/competitive_analysis.json",
    "Campaign Setup Plan": "ai-ads-output/campaign_setup_plan.json",
    "Image Prompt Strategy": "ai-ads-output/image_prompt_strategy.json",
    "Optimization Review": "ai-ads-output/optimization_review.md",
}

tabs = st.tabs(output_files.keys())

for tab, (title, file_path) in zip(tabs, output_files.items()):
    with tab:
        if os.path.exists(file_path):
            if file_path.endswith(".json"):
                try:
                    data = load_and_format_json(file_path)
                    st.json(data)
                except (json.JSONDecodeError, TypeError):
                    st.error(f"Could not decode JSON from {file_path}. The file might be empty or malformed.")
                    with open(file_path, "r", encoding="utf-8") as f:
                        st.text(f.read())
            elif file_path.endswith(".md"):
                with open(file_path, "r", encoding="utf-8") as f:
                    st.markdown(f.read())
        else:
            st.info(f"{title} report not generated yet. Run the analysis to see the results.")
