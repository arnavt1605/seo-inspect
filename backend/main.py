from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import backend.scraper as scraper
import backend.nlp_engine as nlp_engine
import backend.llm_call as llm_call  # type: ignore

app = FastAPI(title="SEO Inspect")

#CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"], 
    allow_credentials=True,
    allow_methods=["*"], 
    allow_headers=["*"],
)

class AnalysisRequest(BaseModel):
    keyword: str
    article_text: str

def calculate_numerical_score(user_stats, user_kw, comp_words, similarity, missing_topics):

    score = 100
    if user_stats["word_count"] < comp_words * 0.7: score -= 15
    if user_kw["keyword_count"] == 0: score -= 20
    if user_stats["readability_score"] < 30: score -= 10
    if similarity < 0.5: score -= 15
    if missing_topics: score -= min(20, len(missing_topics) * 2)
    return max(0, int(score))

@app.post("/analyze")
def analyze_content(request: AnalysisRequest):

    u_stats = nlp_engine.get_text_stats(request.article_text)
    u_kw = nlp_engine.get_keyword_metrics(request.article_text, request.keyword)
    u_vec = nlp_engine.get_embedding(request.article_text)
    u_kws = set(nlp_engine.extract_keywords(request.article_text, n=10))
    

    urls = scraper.get_search_results(request.keyword, max=5)
    comp_details = []
    total_words, total_sim = 0, 0.0
    all_comp_kws = set()
    success=0
    
    for url in urls:
        if success >= 5:
            break 
            
        text = scraper.scrape_article(url)
        if not text:
            continue 
            
        c_stats = nlp_engine.get_text_stats(text)
        c_vec = nlp_engine.get_embedding(text)
        sim = nlp_engine.calculate_similarity(u_vec, c_vec)
        c_kws = nlp_engine.extract_keywords(text, n=5)
        
        all_comp_kws.update(c_kws)
        total_words += c_stats["word_count"]
        total_sim += sim
        
        comp_details.append({
            "url": url,
            "word_count": c_stats["word_count"],
            "reading_time_mins": c_stats["reading_time_mins"],
            "similarity_score": round(sim, 2)
        })
        success+=1
        
    if not comp_details:
        raise HTTPException(status_code=500, detail="Failed to scrape competitors. Try another keyword.")
        

    num_comps = len(comp_details)
    avg_words = int(total_words / num_comps)
    avg_sim = round(total_sim / num_comps, 2)
    missing_topics = list(all_comp_kws - u_kws)
    

    numerical_score = calculate_numerical_score(u_stats, u_kw, avg_words, avg_sim, missing_topics)
    
    raw_llm_text = llm_call.generate_ai_insights(request.article_text, request.keyword, u_stats, u_kw, avg_words, avg_sim, missing_topics)
    
    llm_suggestions = [line.strip() for line in raw_llm_text.split('\n') if line.strip()]

    seo_titles = llm_call.generate_seo_titles(request.article_text, request.keyword)

    ai_flag= False
    ai_reason=""

    if avg_sim >= 0.65 and (u_stats["word_count"] < avg_words * 0.6 or len(missing_topics) >= 5):
        ai_flag = True
        ai_reason = "High semantic match but low word count and missing subtopics detected. This pattern suggests the draft might be an AI-generated overview rather than a deeply researched, human-written article."

    
    return {
        "status": "success",
        "user_metrics": {**u_stats, **u_kw},
        "competitor_averages": {
            "word_count": avg_words,
            "semantic_similarity": avg_sim
        },
        "missing_topics": missing_topics[:10],
        "competitor_details": comp_details,
        "ai_warning": {                           
            "is_flagged": ai_flag,
            "reason": ai_reason
        },
        "report": {
            "score": numerical_score,
            "llm_suggestions": llm_suggestions,
            "seo_titles": seo_titles
        }
    }