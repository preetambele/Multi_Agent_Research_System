import streamlit as st
from src.pipelines.pipeline import run_research_pipeline
st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔎",
    layout="wide"
)

# -----------------------------
# Header
# -----------------------------
st.title("🔎 Multi-Agent Research Assistant")
st.markdown(
    """
    Research any topic using:
    - Search Agent
    - Reader Agent
    - Writer Agent
    - Critic Agent
    """
)

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    st.header("Settings")
    topic_example = st.selectbox(
        "Example Topics",
        [
            "",
            "Artificial Intelligence Trends 2026",
            "Quantum Computing",
            "Climate Change",
            "Generative AI in Healthcare",
            "Future of Robotics"
        ]
    )

# -----------------------------
# Input
# -----------------------------
topic = st.text_input(
    "Enter Research Topic",
    value=topic_example
)

run_btn = st.button(
    "🚀 Generate Research Report",
    use_container_width=True
)

# -----------------------------
# Run Pipeline
# -----------------------------
if run_btn:

    if not topic.strip():
        st.warning("Please enter a topic.")
        st.stop()

    try:

        progress = st.progress(0)
        status = st.empty()

        status.info("🔍 Search Agent Working...")
        progress.progress(20)

        result = run_research_pipeline(topic)

        progress.progress(100)
        status.success("✅ Research Completed")

        # -----------------------------
        # Tabs
        # -----------------------------
        tab1, tab2, tab3, tab4 = st.tabs(
            [
                "Search Results",
                "Scraped Content",
                "Research Report",
                "Critic Review"
            ]
        )

        with tab1:
            st.subheader("Search Results")
            st.text_area(
                "",
                result["search_results"],
                height=400
            )

        with tab2:
            st.subheader("Scraped Content")
            st.text_area(
                "",
                result["scraped_content"],
                height=500
            )

        with tab3:
            st.subheader("Final Research Report")
            st.markdown(result["report"])

            st.download_button(
                label="📥 Download Report",
                data=result["report"],
                file_name=f"{topic}_report.txt",
                mime="text/plain"
            )

        with tab4:
            st.subheader("Critic Feedback")
            st.markdown(result["feedback"])

    except Exception as e:
        st.error(f"Error: {str(e)}")