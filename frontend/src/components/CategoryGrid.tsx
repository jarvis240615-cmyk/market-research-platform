"use client";

import Link from "next/link";

interface Category {
  name: string;
  slug: string;
  emoji: string;
  report_count?: number;
}

const defaultCategories: Category[] = [
  { name: "Healthcare", slug: "healthcare", emoji: "🏥", report_count: 420 },
  { name: "Technology", slug: "technology", emoji: "💻", report_count: 385 },
  { name: "Energy & Power", slug: "energy", emoji: "⚡", report_count: 310 },
  { name: "Automotive", slug: "automotive", emoji: "🚗", report_count: 275 },
  { name: "Food & Beverage", slug: "food-beverage", emoji: "🍔", report_count: 260 },
  { name: "Chemicals & Materials", slug: "chemicals", emoji: "🧪", report_count: 245 },
  { name: "Consumer Goods", slug: "consumer-goods", emoji: "🛒", report_count: 230 },
  { name: "Aerospace & Defense", slug: "aerospace-defense", emoji: "✈️", report_count: 195 },
  { name: "Pharmaceuticals", slug: "pharmaceuticals", emoji: "💊", report_count: 340 },
  { name: "Semiconductors", slug: "semiconductors", emoji: "🔬", report_count: 180 },
  { name: "Financial Services", slug: "financial-services", emoji: "🏦", report_count: 210 },
  { name: "Telecom", slug: "telecom", emoji: "📡", report_count: 165 },
];

interface CategoryGridProps {
  categories?: Category[];
}

export default function CategoryGrid({ categories }: CategoryGridProps) {
  const items = categories && categories.length > 0 ? categories : defaultCategories;

  return (
    <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-6 gap-4">
      {items.map((cat) => (
        <Link
          key={cat.slug}
          href={`/industries/${cat.slug}`}
          className="group card card-hover flex flex-col items-center text-center p-5"
        >
          <span className="text-3xl mb-3 group-hover:scale-110 transition-transform">
            {cat.emoji}
          </span>
          <span className="text-sm font-medium text-white mb-1">{cat.name}</span>
          {cat.report_count !== undefined && (
            <span className="inline-flex items-center rounded-full bg-accent-blue/10 px-2 py-0.5 text-xs font-medium text-accent-blue-light">
              {cat.report_count} reports
            </span>
          )}
        </Link>
      ))}
    </div>
  );
}
