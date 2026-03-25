"use client";

import { useEffect, useState, useRef } from "react";
import Link from "next/link";
import {
  Zap,
  DollarSign,
  Brain,
  ShieldCheck,
  Download,
  RotateCcw,
  ArrowRight,
  TrendingUp,
  Globe2,
  Building2,
  FileText,
} from "lucide-react";
import SearchBar from "@/components/SearchBar";
import ReportCard, { ReportCardSkeleton } from "@/components/ReportCard";
import CategoryGrid from "@/components/CategoryGrid";
import { getFeaturedReports } from "@/lib/api";

interface Report {
  title: string;
  slug: string;
  industry: string;
  price: number;
  cagr?: number;
  pages?: number;
  summary?: string;
}

function AnimatedCounter({ target, suffix = "" }: { target: string; suffix?: string }) {
  const [display, setDisplay] = useState("0");
  const ref = useRef<HTMLDivElement>(null);
  const animated = useRef(false);

  useEffect(() => {
    const observer = new IntersectionObserver(
      (entries) => {
        if (entries[0].isIntersecting && !animated.current) {
          animated.current = true;
          const numericTarget = parseInt(target.replace(/[^0-9]/g, ""));
          const duration = 2000;
          const steps = 60;
          const increment = numericTarget / steps;
          let current = 0;
          const timer = setInterval(() => {
            current += increment;
            if (current >= numericTarget) {
              clearInterval(timer);
              setDisplay(target);
            } else {
              setDisplay(
                Math.floor(current).toLocaleString() + suffix
              );
            }
          }, duration / steps);
        }
      },
      { threshold: 0.5 }
    );
    if (ref.current) observer.observe(ref.current);
    return () => observer.disconnect();
  }, [target, suffix]);

  return <div ref={ref}>{display}</div>;
}

export default function HomePage() {
  const [reports, setReports] = useState<Report[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getFeaturedReports()
      .then((data) => {
        const items = Array.isArray(data) ? data : data.results || data.reports || [];
        setReports(items.slice(0, 6));
      })
      .catch(() => {
        setReports([
          {
            title: "Global Electric Vehicle Market Size, Share & Forecast 2024-2032",
            slug: "global-electric-vehicle-market",
            industry: "Automotive",
            price: 4499,
            cagr: 24.3,
            pages: 285,
            summary: "Comprehensive analysis of the global EV market including battery technology trends, charging infrastructure, and regional adoption patterns.",
          },
          {
            title: "Artificial Intelligence in Healthcare Market Analysis & Projections",
            slug: "ai-healthcare-market",
            industry: "Healthcare",
            price: 3999,
            cagr: 38.4,
            pages: 310,
            summary: "In-depth study of AI applications in diagnostics, drug discovery, patient monitoring, and hospital operations.",
          },
          {
            title: "Renewable Energy Market Global Outlook 2024-2030",
            slug: "renewable-energy-market",
            industry: "Energy",
            price: 4299,
            cagr: 16.8,
            pages: 265,
            summary: "Market dynamics of solar, wind, hydroelectric, and emerging renewable technologies with investment analysis.",
          },
          {
            title: "Cloud Computing Infrastructure Market Report 2024",
            slug: "cloud-computing-infrastructure-market",
            industry: "Technology",
            price: 3799,
            cagr: 19.2,
            pages: 240,
            summary: "Analysis of IaaS, PaaS, SaaS market segments with vendor landscape and enterprise adoption trends.",
          },
          {
            title: "Global Semiconductor Market Intelligence Report",
            slug: "global-semiconductor-market",
            industry: "Semiconductors",
            price: 4699,
            cagr: 12.5,
            pages: 320,
            summary: "Supply chain analysis, chip shortage impacts, advanced node development, and geopolitical factors.",
          },
          {
            title: "Plant-Based Food & Protein Market Trends 2024-2030",
            slug: "plant-based-food-market",
            industry: "Food & Beverage",
            price: 3499,
            cagr: 27.1,
            pages: 195,
            summary: "Consumer behavior shifts, product innovation pipeline, and competitive landscape of plant-based alternatives.",
          },
        ]);
      })
      .finally(() => setLoading(false));
  }, []);

  return (
    <>
      {/* Hero */}
      <section className="relative overflow-hidden">
        <div className="absolute inset-0 bg-hero-gradient" />
        <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_center,_rgba(37,99,235,0.15)_0%,_transparent_70%)]" />
        <div className="relative mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-24 md:py-36">
          <div className="text-center max-w-4xl mx-auto">
            <div className="inline-flex items-center gap-2 rounded-full bg-accent-blue/10 border border-accent-blue/20 px-4 py-1.5 mb-6">
              <Zap className="h-4 w-4 text-accent-blue" />
              <span className="text-sm font-medium text-accent-blue-light">
                AI-Powered Intelligence Platform
              </span>
            </div>
            <h1 className="text-4xl sm:text-5xl md:text-6xl font-bold text-white leading-tight tracking-tight">
              Market Research,{" "}
              <span className="bg-gradient-to-r from-accent-blue to-blue-400 bg-clip-text text-transparent">
                Reimagined
              </span>
            </h1>
            <p className="mt-6 text-lg md:text-xl text-gray-400 max-w-2xl mx-auto leading-relaxed">
              Access 10,000+ comprehensive market research reports powered by advanced AI.
              Get actionable intelligence at a fraction of traditional research costs.
            </p>
            <div className="mt-8 max-w-2xl mx-auto">
              <SearchBar large />
            </div>
            <div className="mt-8 flex flex-col sm:flex-row items-center justify-center gap-4">
              <Link href="/reports" className="btn-primary px-8 py-3.5 text-base">
                Browse Reports
                <ArrowRight className="ml-2 h-4 w-4" />
              </Link>
              <Link href="/auth/register" className="btn-secondary px-8 py-3.5 text-base">
                Start Free Trial
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* Stats Bar */}
      <section className="border-y border-border bg-card/50">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-8">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-8">
            {[
              { icon: FileText, value: "10,000", suffix: "+", label: "Research Reports" },
              { icon: Globe2, value: "50", suffix: "+", label: "Industries Covered" },
              { icon: Building2, value: "5,000", suffix: "+", label: "Companies Trust Us" },
              { icon: TrendingUp, value: "98", suffix: "%", label: "Client Satisfaction" },
            ].map((stat) => (
              <div key={stat.label} className="text-center">
                <stat.icon className="h-6 w-6 text-accent-blue mx-auto mb-2" />
                <div className="text-2xl md:text-3xl font-bold text-white">
                  <AnimatedCounter target={stat.value} suffix={stat.suffix} />
                </div>
                <p className="text-sm text-gray-400 mt-1">{stat.label}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Featured Reports */}
      <section className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-20">
        <div className="text-center mb-12">
          <h2 className="section-title">Featured Reports</h2>
          <p className="section-subtitle">
            Our most in-demand market intelligence reports
          </p>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {loading
            ? Array.from({ length: 6 }).map((_, i) => <ReportCardSkeleton key={i} />)
            : reports.map((r) => (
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
        <div className="text-center mt-10">
          <Link href="/reports" className="btn-secondary">
            View All Reports
            <ArrowRight className="ml-2 h-4 w-4" />
          </Link>
        </div>
      </section>

      {/* Industry Categories */}
      <section className="bg-navy-900/40 border-y border-border">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-20">
          <div className="text-center mb-12">
            <h2 className="section-title">Browse by Industry</h2>
            <p className="section-subtitle">
              Find reports across 50+ specialized industry verticals
            </p>
          </div>
          <CategoryGrid />
        </div>
      </section>

      {/* Why Choose Us */}
      <section className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-20">
        <div className="text-center mb-12">
          <h2 className="section-title">Why Choose MarketPulse</h2>
          <p className="section-subtitle">
            Next-generation market research for the modern enterprise
          </p>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {[
            {
              icon: Zap,
              title: "Lightning Fast",
              description:
                "AI-generated reports delivered in hours, not weeks. Stay ahead of market shifts with real-time intelligence that traditional firms simply cannot match.",
              color: "text-gold",
              bg: "bg-gold/10",
            },
            {
              icon: DollarSign,
              title: "Fraction of the Cost",
              description:
                "Get institutional-grade research at 70-90% less than traditional consulting firms. No enterprise contracts needed -- buy only the reports you need.",
              color: "text-emerald-400",
              bg: "bg-emerald-400/10",
            },
            {
              icon: Brain,
              title: "AI-Powered Accuracy",
              description:
                "Advanced AI analyzes millions of data points from proprietary sources to deliver comprehensive, accurate, and actionable market intelligence.",
              color: "text-accent-blue-light",
              bg: "bg-accent-blue/10",
            },
          ].map((item) => (
            <div key={item.title} className="card card-hover text-center">
              <div
                className={`inline-flex h-14 w-14 items-center justify-center rounded-xl ${item.bg} mb-5`}
              >
                <item.icon className={`h-7 w-7 ${item.color}`} />
              </div>
              <h3 className="text-xl font-semibold text-white mb-3">{item.title}</h3>
              <p className="text-gray-400 leading-relaxed">{item.description}</p>
            </div>
          ))}
        </div>
      </section>

      {/* Trust Badges */}
      <section className="border-y border-border bg-card/30">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-16">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {[
              {
                icon: ShieldCheck,
                title: "Secure Payment",
                description: "256-bit SSL encryption powered by Stripe. Your payment data never touches our servers.",
              },
              {
                icon: Download,
                title: "Instant Download",
                description: "Get your report in PDF format immediately after purchase. No waiting, no delays.",
              },
              {
                icon: RotateCcw,
                title: "48-Hour Money Back",
                description: "Not satisfied? Get a full refund within 48 hours of purchase. No questions asked.",
              },
            ].map((item) => (
              <div key={item.title} className="flex items-start gap-4">
                <div className="flex h-12 w-12 shrink-0 items-center justify-center rounded-lg bg-accent-blue/10">
                  <item.icon className="h-6 w-6 text-accent-blue" />
                </div>
                <div>
                  <h3 className="font-semibold text-white mb-1">{item.title}</h3>
                  <p className="text-sm text-gray-400 leading-relaxed">
                    {item.description}
                  </p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-20">
        <div className="relative overflow-hidden rounded-2xl bg-gradient-to-r from-accent-blue-dark to-accent-blue p-12 text-center">
          <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_top_right,_rgba(255,255,255,0.1)_0%,_transparent_60%)]" />
          <div className="relative">
            <h2 className="text-3xl md:text-4xl font-bold text-white mb-4">
              Ready to Make Smarter Decisions?
            </h2>
            <p className="text-lg text-blue-100 max-w-2xl mx-auto mb-8">
              Join 5,000+ companies using MarketPulse to drive strategic growth.
              Get instant access to actionable market intelligence.
            </p>
            <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
              <Link
                href="/reports"
                className="inline-flex items-center justify-center rounded-lg bg-white px-8 py-3.5 text-sm font-semibold text-accent-blue-dark hover:bg-gray-100 transition-colors"
              >
                Explore Reports
                <ArrowRight className="ml-2 h-4 w-4" />
              </Link>
              <Link
                href="/auth/register"
                className="inline-flex items-center justify-center rounded-lg border border-white/30 bg-transparent px-8 py-3.5 text-sm font-semibold text-white hover:bg-white/10 transition-colors"
              >
                Create Free Account
              </Link>
            </div>
          </div>
        </div>
      </section>
    </>
  );
}
