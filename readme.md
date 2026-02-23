# SEO Inspect 

**AI-Powered SEO Content Analyzer**

Stop guessing what Google wants. SEO Inspect is a full-stack SaaS application that helps writers improve their search engine rankings by mathematically analyzing their article drafts against live, top-ranking Google competitors, identifying semantic content gaps, and generating actionable optimizations using AI.

##  Key Features

- **Live Competitor Benchmarking:** Scrapes the top 3-5 Google search results for a target keyword in real-time.  
- **Fault-Tolerant Extraction:** Uses Trafilatura to cleanly extract article text while bypassing anti-bot protections and filtering out JavaScript UI noise.  
- **Advanced NLP Engine:** Utilizes sentence-transformers and KeyBERT to calculate semantic similarity, readability, and extract highly targeted missing topics (Content Gaps).  
- **AI Content Heuristics:** Automatically flags content that exhibits patterns of generic, unoptimized AI generation.  
- **Generative SEO Insights:** Integrates Sarvam AI to synthesize raw mathematical metrics into strict, human-readable optimization strategies and highly clickable SEO titles.  
- **Modern SaaS UI:** A beautiful, responsive dark-mode dashboard built with Next.js, Tailwind CSS, shadcn/ui, and Aceternity UI.

##  Tech Stack

### Backend (Python REST API)

- FastAPI  
- Uvicorn  
- Sentence-Transformers & KeyBERT (NLP & Embeddings)  
- Trafilatura (Web Scraping)  
- Sarvam AI SDK (Generative Insights & Titles)

### Frontend (React Web App)

- Next.js (App Router)  
- TypeScript  
- Tailwind CSS  
- shadcn/ui (Core components)  
- Aceternity UI (Animations and Hero effects)

## Commands to run the app

- Navigate to *backend* folder and run `uvicorn backend.main:app --reload` first
- Then navigate to *frontend* folder and run `npm run dev`
- Click on `http://localhost:3000` to access the website