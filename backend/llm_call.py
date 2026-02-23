import os
from sarvamai import SarvamAI
from dotenv import load_dotenv

load_dotenv()

client = SarvamAI(api_subscription_key=os.getenv("SARVAM_API_KEY"))

def generate_ai_insights(article_text: str, keyword: str, user_stats: dict, user_kw: dict, comp_words: int, similarity: float, missing_topics: list) -> str:
    
    prompt = f"""
    Analyze this article draft for the keyword: '{keyword}'.
    
    METRICS:
    - User Word Count: {user_stats.get('word_count', 0)} (Competitor Avg: {comp_words})
    - Readability Score: {user_stats.get('readability_score', 0)} 
    - Keyword Density: {user_kw.get('keyword_density', 0)}%
    - Keyword in Intro: {user_kw.get('in_intro', False)}
    - Semantic Similarity to top competitors: {similarity * 100:.0f}%
    - Missing Keywords: {', '.join(missing_topics[:7]) if missing_topics else 'None'}
    
    ARTICLE:
    "{article_text}"
    
    YOUR TASK:
    Provide exactly 4 highly specific, actionable bullet points to improve this article's SEO ranking. 
    Base your advice ONLY on the hard data and the text provided. 
    Use only plain numbered lists and sentences. Do NOT use Markdown, asterisks, or dashes.
    """

    try:
        response = client.chat.completions(
            messages=[
                {"role": "system", "content": "You are a ruthless, highly technical SEO Editor."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
            top_p=1,
            max_tokens=1000,
        )
        
        # Note: If Sarvam returns a dictionary instead of an object, this might need to be response['choices'][0]['message']['content']
        return response.choices[0].message.content.strip()
        
    except Exception as e:
        print(f"Sarvam API Error (Insights): {e}")
        return "AI Insights currently unavailable. Check your api key and connection"
    
def generate_seo_titles(article_text: str, keyword: str) -> list:
    
    prompt = f"""
    Based on the following article draft, generate 3 highly engaging, click-worthy SEO titles targeting the keyword: '{keyword}'.
    
    The titles should be under 60 characters if possible, and designed to maximize Click-Through Rate (CTR) on Google.
    
    ARTICLE:
    "{article_text}"
    
    Output ONLY the 3 titles as a plain numbered list. Do not include any other text.
    """

    try:
        response = client.chat.completions(
            messages=[
                {"role": "system", "content": "You are an expert SEO Copywriter."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5,
            top_p=1,
            max_tokens=500,
        )
        
        raw_titles = response.choices[0].message.content.strip()
        
        clean_titles = [line.strip() for line in raw_titles.split('\n') if line.strip()]
        return clean_titles
        
    except Exception as e:
        print(f"Sarvam API Error (Titles): {e}")
        return ["AI Title Generation Unavailable"]



