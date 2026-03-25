import { Metadata } from "next";
import IndustryClient from "./IndustryClient";

interface Props {
  params: { slug: string };
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = params;
  const name = slug
    .split("-")
    .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
    .join(" ");

  try {
    const apiUrl = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
    const res = await fetch(`${apiUrl}/api/categories/${slug}`, {
      next: { revalidate: 3600 },
    });
    if (res.ok) {
      const data = await res.json();
      return {
        title: `${data.name || name} Market Research Reports`,
        description:
          data.description ||
          `Browse comprehensive market research reports in the ${name} industry. In-depth analysis, forecasts, and competitive intelligence.`,
      };
    }
  } catch {}

  return {
    title: `${name} Market Research Reports`,
    description: `Browse comprehensive market research reports in the ${name} industry. In-depth analysis, forecasts, and competitive intelligence.`,
  };
}

export default function IndustryPage({ params }: Props) {
  return <IndustryClient slug={params.slug} />;
}
