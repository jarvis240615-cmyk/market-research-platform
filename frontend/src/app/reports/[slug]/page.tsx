import { Metadata } from "next";
import ReportDetailClient from "./ReportDetailClient";

interface Props {
  params: { slug: string };
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = params;
  const siteUrl = process.env.NEXT_PUBLIC_SITE_URL || "http://localhost:3000";
  let title = slug
    .split("-")
    .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
    .join(" ");

  try {
    const apiUrl = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
    const res = await fetch(`${apiUrl}/api/reports/${slug}`, {
      next: { revalidate: 3600 },
    });
    if (res.ok) {
      const data = await res.json();
      title = data.title || title;
      return {
        title: `${title} | Market Research Report`,
        description:
          data.summary ||
          `Comprehensive market research report: ${title}. Detailed analysis with market size, growth forecast, competitive landscape, and trends.`,
        openGraph: {
          title,
          description: data.summary,
          url: `${siteUrl}/reports/${slug}`,
          type: "website",
        },
      };
    }
  } catch {}

  return {
    title: `${title} | Market Research Report`,
    description: `Comprehensive market research report: ${title}. Detailed analysis with market size, growth forecast, competitive landscape, and trends.`,
  };
}

export default function ReportDetailPage({ params }: Props) {
  return <ReportDetailClient slug={params.slug} />;
}
