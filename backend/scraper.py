from ddgs import DDGS
import trafilatura

# To fetch the top ranking urls for a given keyword
def get_search_results(keyword: str, max: int = 5) -> list:
    urls = []
    try:
        with DDGS() as ddgs:
            results = ddgs.text(keyword, max_results=max)
            for r in results:
                urls.append(r.get('href'))
    except Exception as e:
        print(f"Search failed for '{keyword}': {e}")
    
    return urls

# Download and extract the main article text from a URL
def scrape_article(url: str) -> str:

    try:
        downloaded = trafilatura.fetch_url(url)
        if downloaded:
            text = trafilatura.extract(downloaded)

            if text:
                return text.strip() 
            else:
                return None
            
    except Exception as e:
        print(f"Scraping failed for {url}: {e}")
    
    return None