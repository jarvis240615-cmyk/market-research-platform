import Link from "next/link";
import { ArrowRight, FileText, TrendingUp } from "lucide-react";

interface ReportCardProps {
  title: string;
  slug: string;
  industry: string;
  price: number;
  cagr?: number;
  pages?: number;
  summary?: string;
}

export default function ReportCard({
  title,
  slug,
  industry,
  price,
  cagr,
  pages,
  summary,
}: ReportCardProps) {
  return (
    <Link href={`/reports/${slug}`} className="group block">
      <div className="card card-hover h-full flex flex-col">
        <div className="flex items-center gap-2 mb-3">
          <span className="inline-flex items-center rounded-full bg-accent-blue/10 px-3 py-1 text-xs font-medium text-accent-blue-light">
            {industry}
          </span>
          {cagr && cagr > 0 && (
            <span className="inline-flex items-center gap-1 rounded-full bg-emerald-500/10 px-3 py-1 text-xs font-medium text-emerald-400">
              <TrendingUp className="h-3 w-3" />
              {cagr}% CAGR
            </span>
          )}
        </div>

        <h3 className="text-base font-semibold text-white leading-snug mb-2 line-clamp-2 group-hover:text-accent-blue-light transition-colors">
          {title}
        </h3>

        {summary && (
          <p className="text-sm text-gray-400 line-clamp-2 mb-4 flex-1">
            {summary}
          </p>
        )}

        {!summary && <div className="flex-1" />}

        <div className="flex items-center justify-between mt-auto pt-4 border-t border-border">
          <div className="flex items-center gap-4">
            <span className="text-lg font-bold text-white">
              ${price.toLocaleString()}
            </span>
            {pages && (
              <span className="flex items-center gap-1 text-xs text-gray-500">
                <FileText className="h-3 w-3" />
                {pages} pages
              </span>
            )}
          </div>
          <span className="flex items-center gap-1 text-sm font-medium text-accent-blue group-hover:gap-2 transition-all">
            View <ArrowRight className="h-4 w-4" />
          </span>
        </div>
      </div>
    </Link>
  );
}

export function ReportCardSkeleton() {
  return (
    <div className="card h-full flex flex-col">
      <div className="flex items-center gap-2 mb-3">
        <div className="skeleton h-6 w-24 rounded-full" />
        <div className="skeleton h-6 w-20 rounded-full" />
      </div>
      <div className="skeleton h-5 w-full mb-2" />
      <div className="skeleton h-5 w-3/4 mb-4" />
      <div className="skeleton h-4 w-full mb-1" />
      <div className="skeleton h-4 w-2/3 mb-4" />
      <div className="flex-1" />
      <div className="flex items-center justify-between pt-4 border-t border-border">
        <div className="skeleton h-6 w-20" />
        <div className="skeleton h-5 w-16" />
      </div>
    </div>
  );
}
