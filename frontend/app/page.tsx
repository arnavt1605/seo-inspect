"use client";

import Link from "next/link";
import { BackgroundLines } from "@/components/ui/background-lines";
import { TypewriterEffectSmooth } from "@/components/ui/typewriter-effect";

export default function Home() {

  const words = [
    { text: "SEO", className: "text-white" },
    { text: "Inspect", className: "text-white" },
    { text: "-", className: "text-white" },
    { text: "AI", className: "text-white" },
    { text: "Powered", className: "text-white" },
    { text: "SEO", className: "text-white" },
    { text: "Content", className: "text-white" },
    { text: "Analyzer.", className: "text-blue-500" }, 
  ];

  return (
    <main className="min-h-screen w-full bg-black flex flex-col items-center justify-center overflow-hidden">

      <BackgroundLines className="flex items-center justify-center w-full flex-col px-4">
        
        <div className="z-20 relative">
          <TypewriterEffectSmooth words={words} />
        </div>
        
        <p className="max-w-2xl mx-auto text-sm md:text-lg text-neutral-400 text-center mt-2 z-20 relative">
          Smarter content analysis for stronger SEO and measurable search performance.
        </p>
        
        <div className="mt-8 z-20 relative">
          <Link href="/analyze">
            <button className="bg-white text-black px-8 py-3 rounded-full font-semibold hover:bg-gray-200 transition-colors duration-200">
              Get Started
            </button>
          </Link>
        </div>

      </BackgroundLines>
    </main>
  );
}