"use client";

import { useState } from "react";

interface AnalysisResult {
  status: string;
  user_metrics: { 
    word_count: number; 
    readability_score: number; 
    reading_time_mins: number;
  };
  competitor_averages: { 
    word_count: number; 
    semantic_similarity: number; 
  };
  missing_topics: string[];
  report: { 
    score: number; 
    llm_suggestions: string[]; 
    seo_titles: string[]; 
  };
  competitor_details: {
    url: string;
    word_count: number;
    reading_time_mins: number;
    similarity_score: number;
  }[];
  ai_warning: {
    is_flagged: boolean;
    reason: string;
  };
}

export default function AnalyzePage() {
  const [keyword, setKeyword] = useState("");
  const [article, setArticle] = useState("");
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState<AnalysisResult | null>(null);
  const [error, setError] = useState("");

  const handleAnalyze = async () => {
    if (!keyword || !article) {
      setError("Please provide both a keyword and an article draft.");
      return;
    }

    setLoading(true);
    setError("");
    setResults(null);

    try {
      const response = await fetch("http://localhost:8000/analyze", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          keyword: keyword,
          article_text: article,
        }),
      });

      if (!response.ok) {
        throw new Error("Failed to connect to backend. Is FastAPI running?");
      }

      const data = await response.json();
      setResults(data);
    } 
    catch (err) {
      if (err instanceof Error) {
        setError(err.message);
      } else {
        setError("An unexpected error occurred.");
      }
    } 
    finally {
        setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-black text-white p-8 font-sans">
      <div className="max-w-6xl mx-auto space-y-8">
        
        <div>
          <h1 className="text-3xl font-bold tracking-tight">New Analysis</h1>
          <p className="text-neutral-400">Enter your target keyword and article draft below.</p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="col-span-1 space-y-2">
            <label className="text-sm font-medium text-neutral-300">Target Keyword</label>
            <input
              type="text"
              className="w-full bg-neutral-900 border border-neutral-800 rounded-md p-3 text-white focus:ring-2 focus:ring-blue-500 outline-none"
              placeholder="e.g. best budget laptops"
              value={keyword}
              onChange={(e) => setKeyword(e.target.value)}
            />
          </div>
          <div className="col-span-1 md:col-span-2 space-y-2">
            <label className="text-sm font-medium text-neutral-300">Article Draft</label>
            <textarea
              className="w-full bg-neutral-900 border border-neutral-800 rounded-md p-3 text-white focus:ring-2 focus:ring-blue-500 outline-none h-32"
              placeholder="Paste your content here..."
              value={article}
              onChange={(e) => setArticle(e.target.value)}
            />
          </div>
        </div>

        <button
          onClick={handleAnalyze}
          disabled={loading}
          className={`w-full py-3 rounded-md font-semibold transition-all ${
            loading ? "bg-neutral-800 text-neutral-500" : "bg-white text-black hover:bg-neutral-200"
          }`}
        >
          {loading ? "Loading..." : "Analyze Content"}
        </button>

        {error && <p className="text-red-500 text-center">{error}</p>}

        {results && results.status === "success" && (
          <div className="space-y-8 animate-in fade-in duration-500 pt-8 border-t border-neutral-800">
            

            <div className="grid grid-cols-2 md:grid-cols-5 gap-4">
              <div className="bg-neutral-900 border border-neutral-800 p-6 rounded-xl">
                <p className="text-sm text-neutral-400 mb-1">Overall SEO Score</p>
                <p className={`text-4xl font-bold ${results.report.score >= 80 ? 'text-green-500' : 'text-yellow-500'}`}>
                  {results.report.score}/100
                </p>
              </div>
              <div className="bg-neutral-900 border border-neutral-800 p-6 rounded-xl">
                <p className="text-sm text-neutral-400 mb-1">Semantic Match</p>
                <p className="text-4xl font-bold">{Math.round(results.competitor_averages.semantic_similarity * 100)}%</p>
              </div>
              <div className="bg-neutral-900 border border-neutral-800 p-6 rounded-xl">
                <p className="text-sm text-neutral-400 mb-1">Word Count</p>
                <p className="text-4xl font-bold">{results.user_metrics.word_count}</p>
                <p className="text-xs text-neutral-500 mt-1">Target: {results.competitor_averages.word_count}</p>
              </div>
              <div className="bg-neutral-900 border border-neutral-800 p-6 rounded-xl">
                <p className="text-sm text-neutral-400 mb-1">Readability</p>
                <p className="text-4xl font-bold">{results.user_metrics.readability_score.toFixed(1)}</p>
              </div>
              <div className="bg-neutral-900 border border-neutral-900 p-6 rounded-xl">
                <p className="text-sm text-neutral-400 mb-1">Estd. Reading Time</p>
                <p className="text-3xl font-bold">{results.user_metrics.reading_time_mins} min read</p>
              </div>
            </div>

            
            {results.ai_warning.is_flagged && (
              <div className="bg-yellow-900/20 border border-yellow-700/50 p-4 rounded-xl flex items-start gap-3 animate-in slide-in-from-top-4 duration-500">
                <span className="text-yellow-500 text-xl mt-0.5">⚠️</span>
                <div>
                  <h4 className="text-yellow-500 font-semibold">AI Content Pattern Detected</h4>
                  <p className="text-yellow-200/80 text-sm mt-1">{results.ai_warning.reason}</p>
                </div>
              </div>
            )}


            <div className="bg-neutral-900 border border-neutral-800 p-6 rounded-xl space-y-4">
              <h3 className="text-lg font-semibold text-blue-400 flex items-center gap-2">
                 AI Generated SEO Titles 
              </h3>
              <div className="grid gap-3">
                {results.report.seo_titles.map((title: string, index: number) => (
                  <div key={index} className="bg-black p-4 rounded-lg border border-neutral-800 text-sm">
                    {title}
                  </div>
                ))}
              </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-8">

              <div className="col-span-1 md:col-span-2 space-y-4">
                <h3 className="text-lg font-semibold border-b border-neutral-800 pb-2">Technical Editor Insights</h3>
                <ul className="space-y-4">
                  {results.report.llm_suggestions.map((suggestion: string, index: number) => (
                    <li key={index} className="text-neutral-300 bg-neutral-900/50 p-4 rounded-lg border border-neutral-800/50">
                      {suggestion}
                    </li>
                  ))}
                </ul>
              </div>

              <div className="col-span-1 space-y-4">
                <h3 className="text-lg font-semibold border-b border-neutral-800 pb-2">Content Gaps</h3>
                <div className="flex flex-wrap gap-2">
                  {results.missing_topics.length > 0 ? (
                    results.missing_topics.map((topic: string, index: number) => (
                      <span key={index} className="bg-neutral-800 text-neutral-300 text-xs px-3 py-1 rounded-full border border-neutral-700">
                        {topic}
                      </span>
                    ))
                  ) : (
                    <span className="text-green-500 text-sm">No major gaps found!</span>
                  )}
                </div>
              </div>
            </div>


            <div className="bg-neutral-900 border border-neutral-800 rounded-xl overflow-hidden mt-8">
              <div className="p-6 border-b border-neutral-800 bg-neutral-950/30">
                <h3 className="text-lg font-semibold text-white flex items-center gap-2">
                  Competitor Breakdown
                </h3>
                <p className="text-sm text-neutral-400 mt-1">See exactly who you are competing against on Page 1.</p>
              </div>
              <div className="overflow-x-auto">
                <table className="w-full text-sm text-left text-neutral-300">
                  <thead className="text-xs text-neutral-400 uppercase bg-neutral-900 border-b border-neutral-800">
                    <tr>
                      <th className="px-6 py-4 font-medium">Competitor URL</th>
                      <th className="px-6 py-4 font-medium text-right">Word Count</th>
                      <th className="px-6 py-4 font-medium text-right">Similarity Score</th>
                      <th className="px-6 py-4 font-medium text-right">Est. Read Time</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-neutral-800">
                    {results.competitor_details.map((comp, idx) => (
                      <tr key={idx} className="hover:bg-neutral-800/50 transition-colors">
                        <td className="px-6 py-4 max-w-75 truncate">
                          <a 
                            href={comp.url} 
                            target="_blank" 
                            rel="noopener noreferrer"
                            className="text-blue-400 hover:text-blue-300 hover:underline"
                          >
                            {comp.url}
                          </a>
                        </td>
                        <td className="px-6 py-4 text-right font-mono">{comp.word_count}</td>
                        <td className="px-6 py-4 text-right font-mono">
                          {Math.round(comp.similarity_score * 100)}%
                        </td>
                        <td className="px-6 py-4 text-right text-neutral-400">
                          {comp.reading_time_mins} mins
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>

          </div>
        )}
      </div>
    </div>
  );
}