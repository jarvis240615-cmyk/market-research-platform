"use client";

import { useState, useEffect, useCallback } from "react";
import { useSearchParams } from "next/navigation";
import {
  Search,
  SlidersHorizontal,
  X,
  ChevronLeft,
  ChevronRight,
  FileX,
} from "lucide-react";
import ReportCard, { ReportCardSkeleton } from "@/components/ReportCard";
import { getReports, getCategories } from "@/lib/api";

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
}

const sortOptions = [
  { value: "newest", label: "Newest First" },
  { value: "price_asc", label: "Price: Low to High" },
  { value: "price_desc", label: "Price: High to Low" },
  { value: "popular", label: "Most Popular" },
];

const geographies = [
  "Global",
  "North America",
  "Europe",
  "Asia Pacific",
  "Latin America",
  "Middle East & Africa",
];

const defaultCategories: Category[] = [
  { name: "Healthcare", slug: "healthcare" },
  { name: "Technology", slug: "technology" },
  { name: "Energy & Power", slug: "energy" },
  { name: "Automotive", slug: "automotive" },
  { name: "Food & Beverage", slug: "food-beverage" },
  { name: "Chemicals & Materials", slug: "chemicals" },
  { name: "Consumer Goods", slug: "consumer-goods" },
  { name: "Pharmaceuticals", slug: "pharmaceuticals" },
  { name: "Semiconductors", slug: "semiconductors" },
  { name: "Financial Services", slug: "financial-services" },
  { name: "Aerospace & Defense", slug: "aerospace-defense" },
  { name: "Telecom", slug: "telecom" },
];

export default function ReportsClient() {
  const searchParams = useSearchParams();

  const [reports, setReports] = useState<Report[]>([]);
  const [categories, setCategories] = useState<Category[]>(defaultCategories);
  const [loading, setLoading] = useState(true);
  const [totalPages, setTotalPages] = useState(1);
  const [mobileFiltersOpen, setMobileFiltersOpen] = useState(false);

  const [search, setSearch] = useState(searchParams.get("search") || "");
  const [selectedCategories, setSelectedCategories] = useState<string[]>(
    searchParams.get("category") ? [searchParams.get("category")!] : []
  );
  const [selectedGeo, setSelectedGeo] = useState(searchParams.get("geography") || "");
  const [sort, setSort] = useState(searchParams.get("sort") || "newest");
  const [page, setPage] = useState(Number(searchParams.get("page")) || 1);
  const [priceRange, setPriceRange] = useState<[number, number]>([0, 10000]);

  const activeFilters = [
    ...selectedCategories.map((c) => ({
      key: `cat-${c}`,
      label: categories.find((cat) => cat.slug === c)?.name || c,
      remove: () =>
        setSelectedCategories((prev) => prev.filter((x) => x !== c)),
    })),
    ...(selectedGeo
      ? [
          {
            key: "geo",
            label: selectedGeo,
            remove: () => setSelectedGeo(""),
          },
        ]
      : []),
    ...(priceRange[0] > 0 || priceRange[1] < 10000
      ? [
          {
            key: "price",
            label: `$${priceRange[0].toLocaleString()} - $${priceRange[1].toLocaleString()}`,
            remove: () => setPriceRange([0, 10000]),
          },
        ]
      : []),
  ];

  const fetchReports = useCallback(async () => {
    setLoading(true);
    try {
      const data = await getReports({
        page,
        limit: 9,
        category: selectedCategories.join(",") || undefined,
        sort,
        search: search || undefined,
        geography: selectedGeo || undefined,
        min_price: priceRange[0] > 0 ? priceRange[0] : undefined,
        max_price: priceRange[1] < 10000 ? priceRange[1] : undefined,
      });
      const items = Array.isArray(data) ? data : data.results || data.reports || [];
      setReports(items);
      setTotalPages(data.total_pages || Math.ceil((data.total || items.length) / 9) || 1);
    } catch {
      setReports([
        {
          title: "Global Electric Vehicle Market Size, Share & Forecast 2024-2032",
          slug: "global-electric-vehicle-market",
          industry: "Automotive",
          price: 4499,
          cagr: 24.3,
          pages: 285,
          summary: "Comprehensive analysis of the global EV market including battery technology trends.",
        },
        {
          title: "Artificial Intelligence in Healthcare Market Analysis",
          slug: "ai-healthcare-market",
          industry: "Healthcare",
          price: 3999,
          cagr: 38.4,
          pages: 310,
          summary: "In-depth study of AI applications in diagnostics and drug discovery.",
        },
        {
          title: "Renewable Energy Market Global Outlook 2024-2030",
          slug: "renewable-energy-market",
          industry: "Energy",
          price: 4299,
          cagr: 16.8,
          pages: 265,
          summary: "Market dynamics of solar, wind, and emerging renewable technologies.",
        },
        {
          title: "Cloud Computing Infrastructure Market Report 2024",
          slug: "cloud-computing-infrastructure-market",
          industry: "Technology",
          price: 3799,
          cagr: 19.2,
          pages: 240,
          summary: "Analysis of IaaS, PaaS, SaaS market segments with vendor landscape.",
        },
        {
          title: "Global Semiconductor Market Intelligence Report",
          slug: "global-semiconductor-market",
          industry: "Semiconductors",
          price: 4699,
          cagr: 12.5,
          pages: 320,
          summary: "Supply chain analysis, chip shortage impacts, and advanced node development.",
        },
        {
          title: "Plant-Based Food & Protein Market Trends 2024-2030",
          slug: "plant-based-food-market",
          industry: "Food & Beverage",
          price: 3499,
          cagr: 27.1,
          pages: 195,
          summary: "Consumer behavior shifts and competitive landscape of plant-based alternatives.",
        },
        {
          title: "Cybersecurity Market Analysis & Growth Forecast",
          slug: "cybersecurity-market",
          industry: "Technology",
          price: 4199,
          cagr: 14.3,
          pages: 275,
          summary: "Threat landscape evolution, zero-trust adoption, and market vendor analysis.",
        },
        {
          title: "Global Pharmaceutical CDMO Market Report",
          slug: "pharmaceutical-cdmo-market",
          industry: "Pharmaceuticals",
          price: 4899,
          cagr: 11.2,
          pages: 290,
          summary: "Contract development and manufacturing organization market dynamics.",
        },
        {
          title: "5G Infrastructure & Services Market Outlook",
          slug: "5g-infrastructure-market",
          industry: "Telecom",
          price: 3899,
          cagr: 21.7,
          pages: 255,
          summary: "Network deployment timeline, enterprise adoption, and monetization strategies.",
        },
      ]);
      setTotalPages(5);
    } finally {
      setLoading(false);
    }
  }, [page, selectedCategories, sort, search, selectedGeo, priceRange]);

  useEffect(() => {
    getCategories()
      .then((data) => {
        const items = Array.isArray(data) ? data : data.results || [];
        if (items.length > 0) setCategories(items);
      })
      .catch(() => {});
  }, []);

  useEffect(() => {
    fetchReports();
  }, [fetchReports]);

  function toggleCategory(slug: string) {
    setPage(1);
    setSelectedCategories((prev) =>
      prev.includes(slug) ? prev.filter((c) => c !== slug) : [...prev, slug]
    );
  }

  const FilterSidebar = () => (
    <div className="space-y-8">
      <div>
        <h3 className="text-sm font-semibold text-white uppercase tracking-wider mb-3">
          Industry
        </h3>
        <div className="space-y-2 max-h-64 overflow-y-auto pr-2">
          {categories.map((cat) => (
            <label
              key={cat.slug}
              className="flex items-center gap-2.5 cursor-pointer group"
            >
              <input
                type="checkbox"
                checked={selectedCategories.includes(cat.slug)}
                onChange={() => toggleCategory(cat.slug)}
                className="h-4 w-4 rounded border-border bg-navy-900 text-accent-blue focus:ring-accent-blue focus:ring-offset-navy-950"
              />
              <span className="text-sm text-gray-400 group-hover:text-white transition-colors">
                {cat.name}
              </span>
            </label>
          ))}
        </div>
      </div>

      <div>
        <h3 className="text-sm font-semibold text-white uppercase tracking-wider mb-3">
          Price Range
        </h3>
        <div className="space-y-3">
          <input
            type="range"
            min={0}
            max={10000}
            step={500}
            value={priceRange[1]}
            onChange={(e) => {
              setPriceRange([priceRange[0], Number(e.target.value)]);
              setPage(1);
            }}
            className="w-full accent-accent-blue"
          />
          <div className="flex items-center justify-between text-sm text-gray-400">
            <span>${priceRange[0].toLocaleString()}</span>
            <span>${priceRange[1].toLocaleString()}</span>
          </div>
        </div>
      </div>

      <div>
        <h3 className="text-sm font-semibold text-white uppercase tracking-wider mb-3">
          Geography
        </h3>
        <select
          value={selectedGeo}
          onChange={(e) => {
            setSelectedGeo(e.target.value);
            setPage(1);
          }}
          className="input-field text-sm"
        >
          <option value="">All Regions</option>
          {geographies.map((geo) => (
            <option key={geo} value={geo}>
              {geo}
            </option>
          ))}
        </select>
      </div>
    </div>
  );

  return (
    <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-white">Market Research Reports</h1>
        <p className="mt-2 text-gray-400">
          Browse our comprehensive library of AI-powered market intelligence reports
        </p>
      </div>

      <div className="flex gap-8">
        {/* Desktop Sidebar */}
        <aside className="hidden lg:block w-64 shrink-0">
          <div className="sticky top-24 card">
            <FilterSidebar />
          </div>
        </aside>

        {/* Main Content */}
        <div className="flex-1 min-w-0">
          {/* Top Bar */}
          <div className="flex flex-col sm:flex-row gap-4 mb-6">
            <div className="relative flex-1">
              <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-gray-500" />
              <input
                type="text"
                value={search}
                onChange={(e) => {
                  setSearch(e.target.value);
                  setPage(1);
                }}
                placeholder="Search reports..."
                className="input-field pl-10 text-sm"
              />
            </div>
            <div className="flex gap-3">
              <button
                className="lg:hidden btn-secondary text-sm px-4 py-2"
                onClick={() => setMobileFiltersOpen(true)}
              >
                <SlidersHorizontal className="h-4 w-4 mr-2" />
                Filters
              </button>
              <select
                value={sort}
                onChange={(e) => {
                  setSort(e.target.value);
                  setPage(1);
                }}
                className="input-field text-sm w-auto min-w-[180px]"
              >
                {sortOptions.map((opt) => (
                  <option key={opt.value} value={opt.value}>
                    {opt.label}
                  </option>
                ))}
              </select>
            </div>
          </div>

          {/* Active Filters */}
          {activeFilters.length > 0 && (
            <div className="flex flex-wrap gap-2 mb-6">
              {activeFilters.map((f) => (
                <span
                  key={f.key}
                  className="inline-flex items-center gap-1.5 rounded-full bg-accent-blue/10 border border-accent-blue/20 px-3 py-1 text-xs font-medium text-accent-blue-light"
                >
                  {f.label}
                  <button onClick={f.remove} className="hover:text-white transition-colors">
                    <X className="h-3 w-3" />
                  </button>
                </span>
              ))}
              <button
                onClick={() => {
                  setSelectedCategories([]);
                  setSelectedGeo("");
                  setPriceRange([0, 10000]);
                  setPage(1);
                }}
                className="text-xs text-gray-500 hover:text-white transition-colors"
              >
                Clear all
              </button>
            </div>
          )}

          {/* Results */}
          {loading ? (
            <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6">
              {Array.from({ length: 9 }).map((_, i) => (
                <ReportCardSkeleton key={i} />
              ))}
            </div>
          ) : reports.length === 0 ? (
            <div className="text-center py-20">
              <FileX className="h-16 w-16 text-gray-600 mx-auto mb-4" />
              <h3 className="text-xl font-semibold text-white mb-2">No reports found</h3>
              <p className="text-gray-400 mb-6">
                Try adjusting your filters or search query
              </p>
              <button
                onClick={() => {
                  setSearch("");
                  setSelectedCategories([]);
                  setSelectedGeo("");
                  setPriceRange([0, 10000]);
                  setPage(1);
                }}
                className="btn-secondary text-sm"
              >
                Reset Filters
              </button>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6">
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
          )}

          {/* Pagination */}
          {!loading && reports.length > 0 && totalPages > 1 && (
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
        </div>
      </div>

      {/* Mobile Filters Drawer */}
      {mobileFiltersOpen && (
        <div className="fixed inset-0 z-50 lg:hidden">
          <div
            className="absolute inset-0 bg-black/60"
            onClick={() => setMobileFiltersOpen(false)}
          />
          <div className="absolute right-0 top-0 bottom-0 w-80 bg-navy-950 border-l border-border p-6 overflow-y-auto">
            <div className="flex items-center justify-between mb-6">
              <h2 className="text-lg font-semibold text-white">Filters</h2>
              <button
                onClick={() => setMobileFiltersOpen(false)}
                className="text-gray-400 hover:text-white"
              >
                <X className="h-5 w-5" />
              </button>
            </div>
            <FilterSidebar />
            <button
              onClick={() => setMobileFiltersOpen(false)}
              className="btn-primary w-full mt-8"
            >
              Apply Filters
            </button>
          </div>
        </div>
      )}
    </div>
  );
}
