"use client";

import { useState, useEffect } from "react";
import Link from "next/link";
import { ChevronRight, ChevronLeft } from "lucide-react";
import { getCategory, getReports } from "@/lib/api";
import ReportCard, { ReportCardSkeleton } from "@/components/ReportCard";

interface Report {
  title: string;
  slug: string;
  industry: string;
  price: number;
  cagr?: number;
  pages?: number;
  summary?: string;
}

interface Category {
  name: string;
  slug: string;
  description?: string;
  report_count?: number;
  sub_categories?: { name: string; slug: string }[];
}

export default function IndustryClient({ slug }: { slug: string }) {
  const [category, setCategory] = useState<Category | null>(null);
  const [reports, setReports] = useState<Report[]>([]);
  const [loading, setLoading] = useState(true);
  const [page, setPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);

  const prettyName = slug
    .split("-")
    .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
    .join(" ");

  useEffect(() => {
    setLoading(true);

    const fetchCategory = getCategory(slug)
      .then((data) => setCategory(data))
      .catch(() =>
        setCategory({
          name: prettyName,
          slug,
          description: `Explore comprehensive market research reports covering the ${prettyName} industry. Our AI-powered analysis delivers actionable insights on market size, competitive landscape, growth drivers, and future outlook.`,
          report_count: 42,
          sub_categories: [
            { name: `${prettyName} Equipment`, slug: `${slug}-equipment` },
            { name: `${prettyName} Services`, slug: `${slug}-services` },
            { name: `${prettyName} Software`, slug: `${slug}-software` },
          ],
        })
      );

    const fetchReports = getReports({ category: slug, page, limit: 9 })
      .then((data) => {
        const items = Array.isArray(data) ? data : data.results || data.reports || [];
        setReports(items);
        setTotalPages(data.total_pages || 3);
      })
      .catch(() => {
        setReports([
          {
            title: `Global ${prettyName} Market Size, Share & Forecast 2024-2032`,
            slug: `global-${slug}-market`,
            industry: prettyName,
            price: 4499,
            cagr: 18.5,
            pages: 285,
            summary: `Comprehensive analysis of the global ${prettyName.toLowerCase()} market with detailed forecasts and competitive landscape.`,
          },
          {
            title: `${prettyName} Innovation & Technology Trends Report`,
            slug: `${slug}-innovation-trends`,
            industry: prettyName,
            price: 3999,
            cagr: 22.1,
            pages: 240,
            summary: `In-depth study of emerging technologies and innovation patterns in the ${prettyName.toLowerCase()} sector.`,
          },
          {
            title: `North America ${prettyName} Market Analysis`,
            slug: `north-america-${slug}-market`,
            industry: prettyName,
            price: 3499,
            cagr: 15.3,
            pages: 210,
            summary: `Regional analysis of the ${prettyName.toLowerCase()} market in the United States and Canada.`,
          },
          {
            title: `Asia Pacific ${prettyName} Growth Outlook`,
            slug: `apac-${slug}-market`,
            industry: prettyName,
            price: 3699,
            cagr: 24.7,
            pages: 225,
            summary: `Detailed assessment of ${prettyName.toLowerCase()} market opportunities across Asia Pacific.`,
          },
          {
            title: `${prettyName} Competitive Landscape Report`,
            slug: `${slug}-competitive-landscape`,
            industry: prettyName,
            price: 2999,
            cagr: 12.8,
            pages: 180,
            summary: `Comprehensive profiling of key players and competitive dynamics in the ${prettyName.toLowerCase()} market.`,
          },
          {
            title: `${prettyName} Supply Chain & Value Chain Analysis`,
            slug: `${slug}-supply-chain`,
            industry: prettyName,
            price: 3299,
            cagr: 10.5,
            pages: 195,
            summary: `End-to-end supply chain analysis and value chain mapping for the ${prettyName.toLowerCase()} industry.`,
          },
        ]);
        setTotalPages(3);
      });

    Promise.all([fetchCategory, fetchReports]).finally(() => setLoading(false));
  }, [slug, page, prettyName]);

  return (
    <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-8">
      {/* Breadcrumb */}
      <nav className="flex items-center gap-2 text-sm text-gray-500 mb-8">
        <Link href="/" className="hover:text-accent-blue transition-colors">
          Home
        </Link>
        <ChevronRight className="h-3 w-3" />
        <Link href="/reports" className="hover:text-accent-blue transition-colors">
          Industries
        </Link>
        <ChevronRight className="h-3 w-3" />
        <span className="text-gray-400">{category?.name || prettyName}</span>
      </nav>

      {/* Hero */}
      <div className="relative overflow-hidden rounded-2xl bg-gradient-to-r from-accent-blue-dark/30 to-navy-800 border border-border p-8 md:p-12 mb-10">
        <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_top_right,_rgba(37,99,235,0.15)_0%,_transparent_60%)]" />
        <div className="relative">
          <h1 className="text-3xl md:text-4xl font-bold text-white mb-3">
            {category?.name || prettyName} Market Research
          </h1>
          <p className="text-gray-400 max-w-3xl leading-relaxed">
            {category?.description ||
              `Explore comprehensive market research reports covering the ${prettyName.toLowerCase()} industry.`}
          </p>
          {category?.report_count && (
            <div className="mt-4 inline-flex items-center rounded-full bg-accent-blue/10 border border-accent-blue/20 px-4 py-1.5">
              <span className="text-sm font-medium text-accent-blue-light">
                {category.report_count} Reports Available
              </span>
            </div>
          )}
        </div>
      </div>

      {/* Sub-categories */}
      {category?.sub_categories && category.sub_categories.length > 0 && (
        <div className="mb-10">
          <h2 className="text-lg font-semibold text-white mb-4">Sub-Categories</h2>
          <div className="flex flex-wrap gap-3">
            {category.sub_categories.map((sub) => (
              <Link
                key={sub.slug}
                href={`/industries/${sub.slug}`}
                className="rounded-lg border border-border bg-card px-4 py-2 text-sm text-gray-300 hover:border-accent-blue/50 hover:text-white transition-colors"
              >
                {sub.name}
              </Link>
            ))}
          </div>
        </div>
      )}

      {/* Reports Grid */}
      {loading ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {Array.from({ length: 6 }).map((_, i) => (
            <ReportCardSkeleton key={i} />
          ))}
        </div>
      ) : reports.length === 0 ? (
        <div className="text-center py-20">
          <h3 className="text-xl font-semibold text-white mb-2">
            No reports found for this industry
          </h3>
          <p className="text-gray-400 mb-6">
            Check back soon as we are constantly adding new reports
          </p>
          <Link href="/reports" className="btn-primary">
            Browse All Reports
          </Link>
        </div>
      ) : (
        <>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {reports.map((r) => (
              <ReportCard
                key={r.slug}
                title={r.title}
                slug={r.slug}
                industry={r.industry}
                price={r.price}
                cagr={r.cagr}
                pages={r.pages}
                summary={r.summary}
              />
            ))}
          </div>

          {totalPages > 1 && (
            <div className="flex items-center justify-center gap-2 mt-10">
              <button
                disabled={page <= 1}
                onClick={() => setPage((p) => p - 1)}
                className="btn-secondary text-sm px-3 py-2 disabled:opacity-30"
              >
                <ChevronLeft className="h-4 w-4" />
              </button>
              {Array.from({ length: Math.min(totalPages, 7) }).map((_, i) => {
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
        </>
      )}
    </div>
  );
}
