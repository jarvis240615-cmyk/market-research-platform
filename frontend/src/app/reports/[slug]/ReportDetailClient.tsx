"use client";

import { useState, useEffect } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import {
  ChevronRight,
  FileText,
  TrendingUp,
  Globe2,
  Calendar,
  BookOpen,
  Download,
  ShieldCheck,
  RotateCcw,
  ArrowRight,
  Loader2,
} from "lucide-react";
import * as Accordion from "@radix-ui/react-accordion";
import { getReport, getReports, createCheckoutSession } from "@/lib/api";
import { ProductSchema, FAQSchema, BreadcrumbSchema } from "@/components/SEOHead";
import ReportCard from "@/components/ReportCard";
import { cn } from "@/lib/utils";

interface Report {
  title: string;
  slug: string;
  industry: string;
  category_slug?: string;
  price: number;
  cagr?: number;
  pages?: number;
  summary?: string;
  description?: string;
  key_insights?: string[];
  table_of_contents?: string[];
  competitive_landscape?: string;
  methodology?: string;
  forecast_period?: string;
  base_year?: string;
  geography?: string;
  published_date?: string;
}

const defaultToc = [
  "Executive Summary",
  "Market Overview & Definitions",
  "Market Dynamics (Drivers, Restraints, Opportunities)",
  "Market Size & Forecast by Type",
  "Market Size & Forecast by Application",
  "Market Size & Forecast by Region",
  "Competitive Landscape",
  "Company Profiles",
  "Market Trends & Emerging Technologies",
  "Strategic Recommendations",
  "Research Methodology",
  "Appendix & Data Tables",
];

const defaultInsights = [
  "Market projected to grow at a significant CAGR during the forecast period",
  "North America dominates the market share, followed by Asia Pacific",
  "Key growth drivers include technological advancements and increasing adoption",
  "Rising demand for sustainable solutions presents new opportunities",
  "Strategic partnerships and M&A activities reshaping competitive landscape",
  "Regulatory frameworks evolving to support market expansion",
];

const defaultFaq = [
  {
    question: "What is the forecast period covered in this report?",
    answer:
      "This report covers a comprehensive forecast period from 2024 to 2032, providing both historical data from 2019-2023 and forward-looking projections based on current market trends, industry dynamics, and growth drivers.",
  },
  {
    question: "What methodology is used for market sizing?",
    answer:
      "Our research employs a combination of bottom-up and top-down approaches, utilizing primary interviews with industry stakeholders, secondary research from verified databases, and advanced AI-powered data analysis to ensure accuracy and reliability.",
  },
  {
    question: "Can I get a customized version of this report?",
    answer:
      "Yes, we offer report customization to meet your specific requirements. This can include additional regional analysis, company profiling, competitive benchmarking, or specific market segment deep-dives. Contact our team for custom report pricing.",
  },
  {
    question: "What format is the report delivered in?",
    answer:
      "The report is delivered as a professionally formatted PDF document with high-quality charts, graphs, and data tables. Upon purchase, you receive instant download access through your dashboard.",
  },
  {
    question: "Is there a money-back guarantee?",
    answer:
      "Yes, we offer a 48-hour money-back guarantee. If you are not satisfied with the report quality, you can request a full refund within 48 hours of purchase with no questions asked.",
  },
];

export default function ReportDetailClient({ slug }: { slug: string }) {
  const router = useRouter();
  const [report, setReport] = useState<Report | null>(null);
  const [related, setRelated] = useState<Report[]>([]);
  const [loading, setLoading] = useState(true);
  const [buying, setBuying] = useState(false);
  const [licenseType, setLicenseType] = useState("single");

  const siteUrl = process.env.NEXT_PUBLIC_SITE_URL || "http://localhost:3000";

  useEffect(() => {
    setLoading(true);
    getReport(slug)
      .then((data) => {
        setReport(data);
        if (data.industry) {
          getReports({ category: data.category_slug || data.industry, limit: 3 })
            .then((res) => {
              const items = Array.isArray(res)
                ? res
                : res.results || res.reports || [];
              setRelated(items.filter((r: Report) => r.slug !== slug).slice(0, 3));
            })
            .catch(() => {});
        }
      })
      .catch(() => {
        const fallback: Report = {
          title: slug
            .split("-")
            .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
            .join(" ") + " Market Research Report 2024-2032",
          slug,
          industry: "Technology",
          price: 4499,
          cagr: 18.5,
          pages: 280,
          summary:
            "This comprehensive market research report provides an in-depth analysis of market size, share, trends, and growth forecasts. The study covers key market dynamics including drivers, restraints, and emerging opportunities, along with detailed competitive landscape analysis and strategic insights for stakeholders.",
          description:
            "The market is experiencing significant transformation driven by technological innovation, changing consumer preferences, and evolving regulatory frameworks. This report offers a detailed examination of the current market landscape and provides actionable forecasts for the coming decade. Our AI-powered analysis draws from thousands of data points to deliver insights that traditional research methodologies cannot match in speed or comprehensiveness.",
          forecast_period: "2024-2032",
          base_year: "2023",
          geography: "Global",
          published_date: "2024",
        };
        setReport(fallback);
        setRelated([
          {
            title: "AI in Enterprise Software Market Analysis 2024-2030",
            slug: "ai-enterprise-software-market",
            industry: "Technology",
            price: 3999,
            cagr: 32.1,
            pages: 245,
          },
          {
            title: "Cloud Security Market Size & Growth Forecast",
            slug: "cloud-security-market",
            industry: "Technology",
            price: 4199,
            cagr: 15.8,
            pages: 260,
          },
          {
            title: "IoT Analytics Market Report & Predictions",
            slug: "iot-analytics-market",
            industry: "Technology",
            price: 3799,
            cagr: 22.4,
            pages: 230,
          },
        ]);
      })
      .finally(() => setLoading(false));
  }, [slug]);

  async function handleBuy() {
    setBuying(true);
    try {
      const data = await createCheckoutSession(slug, licenseType);
      if (data.url) {
        window.location.href = data.url;
      } else {
        router.push(`/checkout?report=${slug}&license=${licenseType}`);
      }
    } catch {
      router.push(`/checkout?report=${slug}&license=${licenseType}`);
    } finally {
      setBuying(false);
    }
  }

  if (loading) {
    return (
      <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-8">
        <div className="skeleton h-5 w-64 mb-8" />
        <div className="flex flex-col lg:flex-row gap-8">
          <div className="flex-1 space-y-6">
            <div className="skeleton h-10 w-3/4" />
            <div className="skeleton h-4 w-full" />
            <div className="skeleton h-4 w-full" />
            <div className="skeleton h-4 w-2/3" />
            <div className="skeleton h-64 w-full rounded-xl" />
          </div>
          <div className="w-full lg:w-80 shrink-0">
            <div className="skeleton h-96 w-full rounded-xl" />
          </div>
        </div>
      </div>
    );
  }

  if (!report) return null;

  const toc = report.table_of_contents || defaultToc;
  const insights = report.key_insights || defaultInsights;
  const faq = defaultFaq;

  const priceMap: Record<string, number> = {
    single: report.price,
    team: Math.round(report.price * 1.5),
    enterprise: Math.round(report.price * 2.5),
  };

  return (
    <>
      <BreadcrumbSchema
        items={[
          { name: "Home", url: siteUrl },
          { name: "Reports", url: `${siteUrl}/reports` },
          { name: report.industry, url: `${siteUrl}/industries/${report.category_slug || report.industry.toLowerCase().replace(/ /g, "-")}` },
          { name: report.title, url: `${siteUrl}/reports/${slug}` },
        ]}
      />
      <ProductSchema
        name={report.title}
        description={report.summary || ""}
        price={report.price}
        url={`${siteUrl}/reports/${slug}`}
      />
      <FAQSchema items={faq} />

      <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-8">
        {/* Breadcrumb */}
        <nav className="flex items-center gap-2 text-sm text-gray-500 mb-8 overflow-x-auto">
          <Link href="/" className="hover:text-accent-blue transition-colors whitespace-nowrap">
            Home
          </Link>
          <ChevronRight className="h-3 w-3 shrink-0" />
          <Link href="/reports" className="hover:text-accent-blue transition-colors whitespace-nowrap">
            Reports
          </Link>
          <ChevronRight className="h-3 w-3 shrink-0" />
          <Link
            href={`/industries/${report.category_slug || report.industry.toLowerCase().replace(/ /g, "-")}`}
            className="hover:text-accent-blue transition-colors whitespace-nowrap"
          >
            {report.industry}
          </Link>
          <ChevronRight className="h-3 w-3 shrink-0" />
          <span className="text-gray-400 truncate">{report.title}</span>
        </nav>

        <div className="flex flex-col lg:flex-row gap-8">
          {/* Main Content */}
          <div className="flex-1 min-w-0">
            <h1 className="text-2xl sm:text-3xl lg:text-4xl font-bold text-white leading-tight mb-6">
              {report.title}
            </h1>

            <div className="flex flex-wrap items-center gap-3 mb-8">
              <span className="inline-flex items-center rounded-full bg-accent-blue/10 px-3 py-1 text-sm font-medium text-accent-blue-light">
                {report.industry}
              </span>
              {report.cagr && (
                <span className="inline-flex items-center gap-1 rounded-full bg-emerald-500/10 px-3 py-1 text-sm font-medium text-emerald-400">
                  <TrendingUp className="h-3.5 w-3.5" />
                  {report.cagr}% CAGR
                </span>
              )}
              {report.geography && (
                <span className="inline-flex items-center gap-1 rounded-full bg-purple-500/10 px-3 py-1 text-sm font-medium text-purple-400">
                  <Globe2 className="h-3.5 w-3.5" />
                  {report.geography}
                </span>
              )}
            </div>

            {/* Market Overview */}
            <section className="mb-10">
              <h2 className="text-xl font-semibold text-white mb-4">
                Market Overview
              </h2>
              <div className="card">
                <p className="text-gray-300 leading-relaxed">
                  {report.summary}
                </p>
                {report.description && (
                  <p className="text-gray-300 leading-relaxed mt-4">
                    {report.description}
                  </p>
                )}
              </div>
            </section>

            {/* Key Market Insights */}
            <section className="mb-10">
              <h2 className="text-xl font-semibold text-white mb-4">
                Key Market Insights
              </h2>
              <div className="card">
                <ul className="space-y-3">
                  {insights.map((insight, i) => (
                    <li key={i} className="flex items-start gap-3">
                      <span className="flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-accent-blue/10 text-xs font-bold text-accent-blue mt-0.5">
                        {i + 1}
                      </span>
                      <span className="text-gray-300">{insight}</span>
                    </li>
                  ))}
                </ul>
              </div>
            </section>

            {/* Table of Contents */}
            <section className="mb-10">
              <h2 className="text-xl font-semibold text-white mb-4">
                Table of Contents
              </h2>
              <div className="card">
                <ol className="space-y-2">
                  {toc.map((item, i) => (
                    <li
                      key={i}
                      className="flex items-center gap-3 py-2 border-b border-border last:border-b-0"
                    >
                      <span className="text-sm font-mono text-accent-blue w-8 shrink-0">
                        {String(i + 1).padStart(2, "0")}
                      </span>
                      <span className="text-gray-300">{item}</span>
                    </li>
                  ))}
                </ol>
              </div>
            </section>

            {/* Competitive Landscape */}
            <section className="mb-10">
              <h2 className="text-xl font-semibold text-white mb-4">
                Competitive Landscape
              </h2>
              <div className="card">
                <p className="text-gray-300 leading-relaxed">
                  {report.competitive_landscape ||
                    "The competitive landscape analysis profiles key players operating in the market, their strategic initiatives, financial performance, product portfolios, and recent developments. The report covers market share analysis, competitive benchmarking, and identifies emerging players disrupting the industry. Strategic recommendations for market positioning and growth are included based on comprehensive competitive intelligence."}
                </p>
              </div>
            </section>

            {/* Methodology */}
            <section className="mb-10">
              <h2 className="text-xl font-semibold text-white mb-4">
                Research Methodology
              </h2>
              <div className="card">
                <p className="text-gray-300 leading-relaxed">
                  {report.methodology ||
                    "This report leverages a robust research methodology combining primary research (interviews with C-level executives, industry experts, and key opinion leaders) and secondary research (company filings, industry databases, press releases, and technical journals). Our AI-powered analysis engine processes millions of data points to validate market sizing, identify trends, and generate accurate forecasts. All findings undergo rigorous quality assurance through multi-stage review processes."}
                </p>
              </div>
            </section>

            {/* FAQ */}
            <section className="mb-10">
              <h2 className="text-xl font-semibold text-white mb-4">
                Frequently Asked Questions
              </h2>
              <Accordion.Root type="multiple" className="space-y-3">
                {faq.map((item, i) => (
                  <Accordion.Item
                    key={i}
                    value={`faq-${i}`}
                    className="card overflow-hidden"
                  >
                    <Accordion.Trigger className="flex w-full items-center justify-between text-left group">
                      <span className="text-white font-medium pr-4">
                        {item.question}
                      </span>
                      <ChevronRight className="h-4 w-4 text-gray-500 shrink-0 transition-transform duration-200 group-data-[state=open]:rotate-90" />
                    </Accordion.Trigger>
                    <Accordion.Content className="overflow-hidden data-[state=open]:animate-slide-up">
                      <p className="pt-4 text-gray-400 leading-relaxed">
                        {item.answer}
                      </p>
                    </Accordion.Content>
                  </Accordion.Item>
                ))}
              </Accordion.Root>
            </section>
          </div>

          {/* Sidebar */}
          <aside className="w-full lg:w-80 shrink-0">
            <div className="sticky top-24 space-y-6">
              {/* Price Card */}
              <div className="card">
                <div className="mb-4">
                  <div className="flex items-center gap-2 mb-3">
                    <span className="text-sm text-gray-400">License Type</span>
                  </div>
                  <div className="space-y-2">
                    {[
                      { value: "single", label: "Single User", desc: "1 user" },
                      { value: "team", label: "Team License", desc: "Up to 5 users" },
                      {
                        value: "enterprise",
                        label: "Enterprise",
                        desc: "Unlimited users",
                      },
                    ].map((opt) => (
                      <label
                        key={opt.value}
                        className={cn(
                          "flex items-center justify-between p-3 rounded-lg border cursor-pointer transition-colors",
                          licenseType === opt.value
                            ? "border-accent-blue bg-accent-blue/5"
                            : "border-border hover:border-gray-600"
                        )}
                      >
                        <div className="flex items-center gap-3">
                          <input
                            type="radio"
                            name="license"
                            value={opt.value}
                            checked={licenseType === opt.value}
                            onChange={() => setLicenseType(opt.value)}
                            className="accent-accent-blue"
                          />
                          <div>
                            <div className="text-sm font-medium text-white">
                              {opt.label}
                            </div>
                            <div className="text-xs text-gray-500">{opt.desc}</div>
                          </div>
                        </div>
                        <span className="text-sm font-bold text-white">
                          ${priceMap[opt.value].toLocaleString()}
                        </span>
                      </label>
                    ))}
                  </div>
                </div>

                <div className="text-center mb-4">
                  <span className="text-3xl font-bold text-white">
                    ${priceMap[licenseType].toLocaleString()}
                  </span>
                  <span className="text-gray-500 ml-1">USD</span>
                </div>

                <button
                  onClick={handleBuy}
                  disabled={buying}
                  className="btn-primary w-full py-3.5 text-base mb-3"
                >
                  {buying ? (
                    <Loader2 className="h-5 w-5 animate-spin" />
                  ) : (
                    <>
                      Buy Now
                      <ArrowRight className="ml-2 h-4 w-4" />
                    </>
                  )}
                </button>

                <button className="btn-secondary w-full text-sm">
                  <Download className="h-4 w-4 mr-2" />
                  Download Sample
                </button>
              </div>

              {/* Report Highlights */}
              <div className="card">
                <h3 className="text-sm font-semibold text-white uppercase tracking-wider mb-4">
                  Report Highlights
                </h3>
                <div className="space-y-4">
                  {[
                    { icon: FileText, label: "Pages", value: report.pages ? `${report.pages} Pages` : "280+ Pages" },
                    { icon: TrendingUp, label: "CAGR", value: report.cagr ? `${report.cagr}%` : "N/A" },
                    { icon: Calendar, label: "Forecast", value: report.forecast_period || "2024-2032" },
                    { icon: Globe2, label: "Geography", value: report.geography || "Global" },
                    { icon: BookOpen, label: "Published", value: report.published_date || "2024" },
                  ].map((item) => (
                    <div
                      key={item.label}
                      className="flex items-center justify-between"
                    >
                      <div className="flex items-center gap-2 text-gray-400">
                        <item.icon className="h-4 w-4" />
                        <span className="text-sm">{item.label}</span>
                      </div>
                      <span className="text-sm font-medium text-white">
                        {item.value}
                      </span>
                    </div>
                  ))}
                </div>
              </div>

              {/* Trust */}
              <div className="card space-y-3">
                {[
                  { icon: ShieldCheck, text: "Secure Stripe Payment" },
                  { icon: Download, text: "Instant PDF Download" },
                  { icon: RotateCcw, text: "48-Hour Money Back Guarantee" },
                ].map((item) => (
                  <div key={item.text} className="flex items-center gap-3">
                    <item.icon className="h-4 w-4 text-emerald-400 shrink-0" />
                    <span className="text-sm text-gray-400">{item.text}</span>
                  </div>
                ))}
              </div>
            </div>
          </aside>
        </div>

        {/* Related Reports */}
        {related.length > 0 && (
          <section className="mt-16">
            <h2 className="text-2xl font-bold text-white mb-6">Related Reports</h2>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              {related.map((r) => (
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
          </section>
        )}
      </div>
    </>
  );
}
