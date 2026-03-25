"use client";

import { useState, useEffect } from "react";
import Link from "next/link";
import { Calendar, ChevronRight, Clock, ArrowLeft, Loader2 } from "lucide-react";
import { getBlogPost } from "@/lib/api";
import ReportCard from "@/components/ReportCard";

interface BlogPostData {
  title: string;
  slug: string;
  content: string;
  excerpt?: string;
  date: string;
  category?: string;
  read_time?: string;
  related_reports?: {
    title: string;
    slug: string;
    industry: string;
    price: number;
    cagr?: number;
    pages?: number;
  }[];
}

export default function BlogPostClient({ slug }: { slug: string }) {
  const [post, setPost] = useState<BlogPostData | null>(null);
  const [loading, setLoading] = useState(true);

  const prettyTitle = slug
    .split("-")
    .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
    .join(" ");

  useEffect(() => {
    setLoading(true);
    getBlogPost(slug)
      .then((data) => setPost(data))
      .catch(() => {
        setPost({
          title: prettyTitle,
          slug,
          date: "2024-12-20",
          category: "Industry Insights",
          read_time: "8 min",
          excerpt:
            "An in-depth exploration of the latest market trends and their implications for businesses and investors.",
          content: `
<h2>Introduction</h2>
<p>The global market landscape is evolving at an unprecedented pace, driven by technological innovation, shifting consumer preferences, and dynamic regulatory environments. In this analysis, we explore the key trends shaping industries across the board and provide actionable insights for strategic decision-making.</p>

<h2>Key Market Trends</h2>
<p>Several macro-trends are reshaping the competitive landscape across multiple industries. Digital transformation continues to accelerate, with companies investing heavily in cloud infrastructure, artificial intelligence, and data analytics capabilities.</p>
<p>The convergence of sustainability goals with business strategy has created new market opportunities worth trillions of dollars. Companies that align their growth strategies with environmental objectives are increasingly outperforming their peers.</p>

<h2>Regional Analysis</h2>
<p>North America continues to lead in technology adoption and innovation spending, while Asia Pacific emerges as the fastest-growing region across most industry verticals. European markets are driven by regulatory frameworks that encourage sustainable practices and digital innovation.</p>

<h2>Technology Impact</h2>
<p>Artificial intelligence and machine learning are no longer experimental technologies -- they are becoming core business tools that drive efficiency, innovation, and competitive advantage. Organizations that have successfully integrated AI into their operations report significant improvements in productivity and decision-making speed.</p>
<p>The proliferation of IoT devices and edge computing is creating new data streams that enable more granular market analysis and real-time business intelligence. This technology convergence is particularly impactful in manufacturing, healthcare, and logistics sectors.</p>

<h2>Investment Implications</h2>
<p>For investors and business leaders, understanding these trends is critical for portfolio allocation and strategic planning. Markets with strong CAGR projections, supported by structural demand drivers, represent the most attractive opportunities for long-term value creation.</p>

<h2>Conclusion</h2>
<p>The intersection of technology, sustainability, and demographic shifts is creating a new paradigm for market growth. Companies and investors that understand and adapt to these dynamics will be best positioned to capture emerging opportunities and navigate the challenges ahead.</p>
          `.trim(),
          related_reports: [
            {
              title: "Global AI Market Size & Growth Forecast 2024-2032",
              slug: "global-ai-market",
              industry: "Technology",
              price: 4499,
              cagr: 35.2,
              pages: 310,
            },
            {
              title: "Digital Transformation Market Analysis",
              slug: "digital-transformation-market",
              industry: "Technology",
              price: 3999,
              cagr: 22.1,
              pages: 265,
            },
          ],
        });
      })
      .finally(() => setLoading(false));
  }, [slug, prettyTitle]);

  if (loading) {
    return (
      <div className="flex items-center justify-center py-32">
        <Loader2 className="h-8 w-8 animate-spin text-accent-blue" />
      </div>
    );
  }

  if (!post) return null;

  return (
    <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-8">
      {/* Breadcrumb */}
      <nav className="flex items-center gap-2 text-sm text-gray-500 mb-8">
        <Link href="/" className="hover:text-accent-blue transition-colors">
          Home
        </Link>
        <ChevronRight className="h-3 w-3" />
        <Link href="/blog" className="hover:text-accent-blue transition-colors">
          Blog
        </Link>
        <ChevronRight className="h-3 w-3" />
        <span className="text-gray-400 truncate">{post.title}</span>
      </nav>

      <div className="flex flex-col lg:flex-row gap-10">
        {/* Main Content */}
        <article className="flex-1 min-w-0">
          <Link
            href="/blog"
            className="inline-flex items-center text-sm text-gray-400 hover:text-white transition-colors mb-6"
          >
            <ArrowLeft className="h-4 w-4 mr-2" />
            Back to Blog
          </Link>

          {post.category && (
            <span className="inline-flex items-center rounded-full bg-accent-blue/10 px-3 py-1 text-xs font-medium text-accent-blue-light mb-4">
              {post.category}
            </span>
          )}

          <h1 className="text-3xl sm:text-4xl font-bold text-white leading-tight mb-4">
            {post.title}
          </h1>

          <div className="flex items-center gap-4 text-sm text-gray-500 mb-8 pb-8 border-b border-border">
            <span className="flex items-center gap-1.5">
              <Calendar className="h-4 w-4" />
              {new Date(post.date).toLocaleDateString("en-US", {
                year: "numeric",
                month: "long",
                day: "numeric",
              })}
            </span>
            {post.read_time && (
              <span className="flex items-center gap-1.5">
                <Clock className="h-4 w-4" />
                {post.read_time} read
              </span>
            )}
          </div>

          <div
            className="prose prose-invert prose-lg max-w-none
              prose-headings:text-white prose-headings:font-semibold prose-headings:mt-8 prose-headings:mb-4
              prose-p:text-gray-300 prose-p:leading-relaxed prose-p:mb-4
              prose-a:text-accent-blue prose-a:no-underline hover:prose-a:underline
              prose-strong:text-white
              prose-li:text-gray-300
              prose-blockquote:border-accent-blue prose-blockquote:text-gray-400"
            dangerouslySetInnerHTML={{ __html: post.content }}
          />
        </article>

        {/* Sidebar */}
        <aside className="w-full lg:w-80 shrink-0">
          <div className="sticky top-24 space-y-6">
            {post.related_reports && post.related_reports.length > 0 && (
              <div>
                <h3 className="text-sm font-semibold text-white uppercase tracking-wider mb-4">
                  Related Reports
                </h3>
                <div className="space-y-4">
                  {post.related_reports.map((r) => (
                    <ReportCard
                      key={r.slug}
                      title={r.title}
                      slug={r.slug}
                      industry={r.industry}
                      price={r.price}
                      cagr={r.cagr}
                      pages={r.pages}
                    />
                  ))}
                </div>
              </div>
            )}

            <div className="card">
              <h3 className="text-sm font-semibold text-white mb-3">
                Stay Updated
              </h3>
              <p className="text-sm text-gray-400 mb-4">
                Get the latest market insights delivered to your inbox
              </p>
              <input
                type="email"
                placeholder="your@email.com"
                className="input-field text-sm mb-3"
              />
              <button className="btn-primary w-full text-sm py-2.5">
                Subscribe
              </button>
            </div>
          </div>
        </aside>
      </div>
    </div>
  );
}
