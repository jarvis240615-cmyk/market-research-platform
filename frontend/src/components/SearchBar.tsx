"use client";

import { useState, useEffect, useRef, useCallback } from "react";
import { useRouter } from "next/navigation";
import { Search, X, Loader2 } from "lucide-react";
import { searchReports } from "@/lib/api";
import { cn } from "@/lib/utils";

interface SearchResult {
  slug: string;
  title: string;
  industry: string;
  price: number;
}

interface SearchBarProps {
  large?: boolean;
  className?: string;
}

export default function SearchBar({ large = false, className }: SearchBarProps) {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState<SearchResult[]>([]);
  const [loading, setLoading] = useState(false);
  const [open, setOpen] = useState(false);
  const wrapperRef = useRef<HTMLDivElement>(null);
  const debounceRef = useRef<NodeJS.Timeout | null>(null);
  const router = useRouter();

  const doSearch = useCallback(async (q: string) => {
    if (q.length < 2) {
      setResults([]);
      setOpen(false);
      return;
    }
    setLoading(true);
    try {
      const data = await searchReports(q);
      const items = Array.isArray(data) ? data : data.results || [];
      setResults(items.slice(0, 6));
      setOpen(true);
    } catch {
      setResults([]);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    if (debounceRef.current) clearTimeout(debounceRef.current);
    debounceRef.current = setTimeout(() => doSearch(query), 300);
    return () => {
      if (debounceRef.current) clearTimeout(debounceRef.current);
    };
  }, [query, doSearch]);

  useEffect(() => {
    function handleClickOutside(e: MouseEvent) {
      if (wrapperRef.current && !wrapperRef.current.contains(e.target as Node)) {
        setOpen(false);
      }
    }
    document.addEventListener("mousedown", handleClickOutside);
    return () => document.removeEventListener("mousedown", handleClickOutside);
  }, []);

  function handleSelect(slug: string) {
    setOpen(false);
    setQuery("");
    router.push(`/reports/${slug}`);
  }

  function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (query.trim()) {
      setOpen(false);
      router.push(`/reports?search=${encodeURIComponent(query.trim())}`);
    }
  }

  return (
    <div ref={wrapperRef} className={cn("relative w-full", className)}>
      <form onSubmit={handleSubmit}>
        <div className="relative">
          <Search
            className={cn(
              "absolute left-4 top-1/2 -translate-y-1/2 text-gray-500",
              large ? "h-5 w-5" : "h-4 w-4"
            )}
          />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search market research reports..."
            className={cn(
              "w-full rounded-xl border border-border bg-navy-900 text-white placeholder-gray-500 transition-all focus:border-accent-blue focus:outline-none focus:ring-1 focus:ring-accent-blue",
              large ? "pl-12 pr-12 py-4 text-base" : "pl-10 pr-10 py-3 text-sm"
            )}
            onFocus={() => results.length > 0 && setOpen(true)}
          />
          {query && (
            <button
              type="button"
              onClick={() => {
                setQuery("");
                setResults([]);
                setOpen(false);
              }}
              className="absolute right-4 top-1/2 -translate-y-1/2 text-gray-500 hover:text-gray-300"
            >
              {loading ? (
                <Loader2 className="h-4 w-4 animate-spin" />
              ) : (
                <X className="h-4 w-4" />
              )}
            </button>
          )}
        </div>
      </form>

      {open && results.length > 0 && (
        <div className="absolute top-full left-0 right-0 z-50 mt-2 rounded-xl border border-border bg-navy-900 shadow-2xl shadow-black/40 overflow-hidden">
          {results.map((r) => (
            <button
              key={r.slug}
              onClick={() => handleSelect(r.slug)}
              className="w-full flex items-center justify-between px-4 py-3 text-left hover:bg-card transition-colors border-b border-border last:border-b-0"
            >
              <div className="flex-1 min-w-0">
                <p className="text-sm font-medium text-white truncate">{r.title}</p>
                <p className="text-xs text-gray-500">{r.industry}</p>
              </div>
              <span className="ml-3 text-sm font-semibold text-accent-blue shrink-0">
                ${r.price?.toLocaleString()}
              </span>
            </button>
          ))}
          <button
            onClick={() => {
              setOpen(false);
              router.push(`/reports?search=${encodeURIComponent(query)}`);
            }}
            className="w-full px-4 py-3 text-center text-sm font-medium text-accent-blue hover:bg-card transition-colors"
          >
            View all results for &ldquo;{query}&rdquo;
          </button>
        </div>
      )}
    </div>
  );
}
