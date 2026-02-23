from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama" 
)

def generate_ai_insights(article_text: str, keyword: str, user_stats: dict, user_kw: dict, comp_words: int, similarity: float, missing_topics: list) -> str:
    """Passes metrics to local Ollama (qwen3) for SEO advice."""
    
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
    Do not hallucinate external facts. Tell the user exactly where to inject missing topics or how to adjust their tone.
    Do not include introductory or concluding remarks AT ALL. ONLY PROVIDE THE POINTS NOTHING ELSE.

    Formatting rules:
    - Do NOT use Markdown.
    - Do NOT use **, *, _, #, or bullet symbols.
    - Use only plain numbered lists and sentences.
    """

    try:
        response = client.chat.completions.create(
            model="gemma3:1b", 
            messages=[
                {"role": "system", "content": "You are a highly technical SEO Editor. You provide blunt, data-backed optimization instructions."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"Ollama API Error: {e}")
        return "AI Insights currently unavailable"

# Testing purposes
if __name__ == "__main__":
    test_text = "I think laptops are good. Buying a cheap one saves money."
    test_stats = {"word_count": 11, "readability_score": 85.0}
    test_kw = {"keyword_density": 0.0, "in_intro": False}
    
    insights = generate_ai_insights(test_text, "best budget laptops", test_stats, test_kw, 1500, 0.25, ["battery life", "ram", "ssd"])
    print(insights)