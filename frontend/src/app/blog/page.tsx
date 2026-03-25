"use client";

import { useState, useEffect } from "react";
import Link from "next/link";
import { Calendar, ArrowRight, ChevronLeft, ChevronRight } from "lucide-react";
import { getBlogPosts } from "@/lib/api";

interface BlogPost {
  title: string;
  slug: string;
  excerpt: string;
  date: string;
  category?: string;
  read_time?: string;
}

const fallbackPosts: BlogPost[] = [
  {
    title: "The Rise of AI in Market Research: How Machine Learning is Transforming Industry Analysis",
    slug: "ai-in-market-research",
    excerpt: "Discover how artificial intelligence and machine learning are revolutionizing the way businesses conduct market research, enabling faster and more accurate insights than ever before.",
    date: "2024-12-20",
    category: "Technology",
    read_time: "8 min",
  },
  {
    title: "Electric Vehicle Market Reaches Inflection Point in 2024",
    slug: "ev-market-inflection-2024",
    excerpt: "Global EV sales have crossed the tipping point with major automakers committing to full electrification. We analyze the market dynamics driving this unprecedented shift.",
    date: "2024-12-18",
    category: "Automotive",
    read_time: "6 min",
  },
  {
    title: "Top 10 Fastest-Growing Industries to Watch in 2025",
    slug: "top-industries-2025",
    excerpt: "From quantum computing to precision agriculture, we identify the industries poised for explosive growth in the coming year based on our proprietary market intelligence data.",
    date: "2024-12-15",
    category: "Insights",
    read_time: "10 min",
  },
  {
    title: "Understanding Market CAGR: A Complete Guide for Investors",
    slug: "understanding-market-cagr",
    excerpt: "Learn how Compound Annual Growth Rate (CAGR) is calculated, what it means for market forecasts, and how to use it effectively in your investment decision-making process.",
    date: "2024-12-12",
    category: "Education",
    read_time: "7 min",
  },
  {
    title: "Healthcare AI Market Surpasses $20 Billion: What It Means for the Industry",
    slug: "healthcare-ai-20-billion",
    excerpt: "The healthcare AI market has reached a milestone, with applications in diagnostics, drug discovery, and patient care driving unprecedented adoption across hospitals and clinics.",
    date: "2024-12-10",
    category: "Healthcare",
    read_time: "5 min",
  },
  {
    title: "Semiconductor Supply Chain: Lessons from the Global Chip Shortage",
    slug: "semiconductor-supply-chain-lessons",
    excerpt: "Three years after the global chip shortage, we examine the structural changes in semiconductor supply chains and what they mean for future market stability.",
    date: "2024-12-08",
    category: "Semiconductors",
    read_time: "9 min",
  },
];

export default function BlogPage() {
  const [posts, setPosts] = useState<BlogPost[]>([]);
  const [loading, setLoading] = useState(true);
  const [page, setPage] = useState(1);
  const [totalPages, setTotalPages] = useState(3);

  useEffect(() => {
    setLoading(true);
    getBlogPosts(page)
      .then((data) => {
        const items = Array.isArray(data) ? data : data.results || data.posts || [];
        setPosts(items.length > 0 ? items : fallbackPosts);
        setTotalPages(data.total_pages || 3);
      })
      .catch(() => {
        setPosts(fallbackPosts);
      })
      .finally(() => setLoading(false));
  }, [page]);

  return (
    <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-10">
        <h1 className="text-3xl font-bold text-white">Blog & Insights</h1>
        <p className="mt-2 text-gray-400">
          Industry analysis, market trends, and research methodology insights
        </p>
      </div>

      {loading ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {Array.from({ length: 6 }).map((_, i) => (
            <div key={i} className="card">
              <div className="skeleton h-4 w-20 rounded-full mb-4" />
              <div className="skeleton h-6 w-full mb-2" />
              <div className="skeleton h-6 w-3/4 mb-4" />
              <div className="skeleton h-4 w-full mb-1" />
              <div className="skeleton h-4 w-full mb-1" />
              <div className="skeleton h-4 w-2/3 mb-4" />
              <div className="skeleton h-4 w-24" />
            </div>
          ))}
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {posts.map((post) => (
            <Link
              key={post.slug}
              href={`/blog/${post.slug}`}
              className="group card card-hover flex flex-col"
            >
              {post.category && (
                <span className="inline-flex w-fit items-center rounded-full bg-accent-blue/10 px-3 py-1 text-xs font-medium text-accent-blue-light mb-3">
                  {post.category}
                </span>
              )}
              <h2 className="text-lg font-semibold text-white mb-2 line-clamp-2 group-hover:text-accent-blue-light transition-colors">
                {post.title}
              </h2>
              <p className="text-sm text-gray-400 line-clamp-3 mb-4 flex-1">
                {post.excerpt}
              </p>
              <div className="flex items-center justify-between pt-4 border-t border-border mt-auto">
                <div className="flex items-center gap-3 text-xs text-gray-500">
                  <span className="flex items-center gap-1">
                    <Calendar className="h-3 w-3" />
                    {new Date(post.date).toLocaleDateString("en-US", {
                      year: "numeric",
                      month: "short",
                      day: "numeric",
                    })}
                  </span>
                  {post.read_time && <span>{post.read_time} read</span>}
                </div>
                <span className="flex items-center gap-1 text-sm font-medium text-accent-blue group-hover:gap-2 transition-all">
                  Read <ArrowRight className="h-3.5 w-3.5" />
                </span>
              </div>
            </Link>
          ))}
        </div>
      )}

      {!loading && totalPages > 1 && (
        <div className="flex items-center justify-center gap-2 mt-10">
          <button
            disabled={page <= 1}
            onClick={() => setPage((p) => p - 1)}
            className="btn-secondary text-sm px-3 py-2 disabled:opacity-30"
          >
            <ChevronLeft className="h-4 w-4" />
          </button>
          {Array.from({ length: Math.min(totalPages, 5) }).map((_, i) => {
            const p = i + 1;
            return (
              <button
                key={p}
                onClick={() => setPage(p)}
                className={`h-10 w-10 rounded-lg text-sm font-medium transition-colors ${
                  page === p
                    ? "bg-accent-blue text-white"
                    : "text-gray-400 hover:bg-card hover:text-white"
                }`}
              >
                {p}
              </button>
            );
          })}
          <button
            disabled={page >= totalPages}
            onClick={() => setPage((p) => p + 1)}
            className="btn-secondary text-sm px-3 py-2 disabled:opacity-30"
          >
            <ChevronRight className="h-4 w-4" />
          </button>
        </div>
      )}
    </div>
  );
}
