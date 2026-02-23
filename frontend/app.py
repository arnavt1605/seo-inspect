import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000/analyze"

st.set_page_config(page_title="AI SEO Content Analyzer", layout="wide")

st.title("🚀 SEO Inspect - AI SEO Content Analyzer")
st.markdown("Analyze your draft against top-ranking Google competitors using local AI.")

with st.container():
    col1, col2 = st.columns([1, 2])
    with col1:
        keyword = st.text_input("Target SEO Keyword", placeholder="e.g., best budget laptops")
    with col2:
        article_text = st.text_area("Paste your article draft here:", height=150)
    
    analyze_button = st.button("Analyze Content", type="primary")

st.markdown("---")


if analyze_button:
    if not keyword or not article_text:
        st.warning("Please enter both a keyword and your article text.")
    else:
        with st.spinner("Scraping competitors and running local AI models (this may take a few seconds)..."):
            
            payload = {"keyword": keyword, "article_text": article_text}
            
            try:
                response = requests.post(API_URL, json=payload)
                response.raise_for_status() 
                data = response.json()
                
                st.success("Analysis Complete!")
                

                score = data["report"]["score"]
                st.subheader("📊 Core Metrics")
                
                m1, m2, m3, m4 = st.columns(4)
                
                with m1:
                    if score >= 80: st.metric("Overall SEO Score", f"{score}/100", "Excellent")
                    elif score >= 50: st.metric("Overall SEO Score", f"{score}/100", "Needs Work", delta_color="off")
                    else: st.metric("Overall SEO Score", f"{score}/100", "Poor", delta_color="inverse")
                        
                with m2:
                    sim = data['competitor_averages']['semantic_similarity']
                    st.metric("Semantic Similarity", f"{sim * 100:.0f}%", "Target: > 60%")
                    
                with m3:
                    u_words = data['user_metrics']['word_count']
                    c_words = data['competitor_averages']['word_count']
                    st.metric("Word Count", u_words, delta=f"{u_words - c_words} vs avg competitor")
                    
                with m4:
                    kw_density = data['user_metrics']['keyword_density']
                    st.metric("Keyword Density", f"{kw_density}%", "Target: ~1.0%")

                st.markdown("---")
                
                col_left, col_right = st.columns([1.5, 1])
                
                with col_left:
                    st.subheader("🤖 Local AI Editor Insights")
                    for suggestion in data["report"]["llm_suggestions"]:
                        st.info(suggestion)
                        
                with col_right:
                    st.subheader("🔑 Missing Topics")
                    st.caption("Naturally include these to boost semantic similarity:")
                    missing = data["missing_topics"]
                    if missing:
                        st.markdown(" • ".join([f"**{topic}**" for topic in missing]))
                    else:
                        st.success("You covered all major topics!")
                        
                    st.markdown("---")
                    st.metric("Readability Score", f"{data['user_metrics']['readability_score']:.1f}", "Higher is easier to read")
                
                st.markdown("---")
                

                st.subheader("🔍 Competitor Breakdown")
                st.caption("See exactly who you are competing against on Page 1.")
                
                df = pd.DataFrame(data["competitor_details"])
                

                df = df[["url", "word_count", "similarity_score", "reading_time_mins"]]
                df.columns = ["Competitor URL", "Word Count", "Similarity Score", "Est. Read Time (mins)"]
                
                st.dataframe(df, use_container_width=True, hide_index=True)
                    
            except requests.exceptions.ConnectionError:
                st.error("Failed to connect to backend. Is your FastAPI server running (`uvicorn backend.main:app --reload`)?")
            except Exception as e:
                st.error(f"An error occurred: {e}")