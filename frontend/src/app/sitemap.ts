import { MetadataRoute } from "next";

const siteUrl = process.env.NEXT_PUBLIC_SITE_URL || "http://localhost:3000";
const apiUrl = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const staticPages: MetadataRoute.Sitemap = [
    {
      url: siteUrl,
      lastModified: new Date(),
      changeFrequency: "daily",
      priority: 1,
    },
    {
      url: `${siteUrl}/reports`,
      lastModified: new Date(),
      changeFrequency: "daily",
      priority: 0.9,
    },
    {
      url: `${siteUrl}/blog`,
      lastModified: new Date(),
      changeFrequency: "weekly",
      priority: 0.7,
    },
    {
      url: `${siteUrl}/auth/login`,
      lastModified: new Date(),
      changeFrequency: "monthly",
      priority: 0.3,
    },
    {
      url: `${siteUrl}/auth/register`,
      lastModified: new Date(),
      changeFrequency: "monthly",
      priority: 0.3,
    },
  ];

  let reportPages: MetadataRoute.Sitemap = [];
  let categoryPages: MetadataRoute.Sitemap = [];

  try {
    const reportsRes = await fetch(`${apiUrl}/api/reports?limit=1000`, {
      next: { revalidate: 3600 },
    });
    if (reportsRes.ok) {
      const data = await reportsRes.json();
      const reports = Array.isArray(data) ? data : data.results || data.reports || [];
      reportPages = reports.map(
        (r: { slug: string; updated_at?: string }) => ({
          url: `${siteUrl}/reports/${r.slug}`,
          lastModified: r.updated_at ? new Date(r.updated_at) : new Date(),
          changeFrequency: "weekly" as const,
          priority: 0.8,
        })
      );
    }
  } catch {}

  try {
    const categoriesRes = await fetch(`${apiUrl}/api/categories`, {
      next: { revalidate: 3600 },
    });
    if (categoriesRes.ok) {
      const data = await categoriesRes.json();
      const categories = Array.isArray(data) ? data : data.results || [];
      categoryPages = categories.map(
        (c: { slug: string; updated_at?: string }) => ({
          url: `${siteUrl}/industries/${c.slug}`,
          lastModified: c.updated_at ? new Date(c.updated_at) : new Date(),
          changeFrequency: "weekly" as const,
          priority: 0.7,
        })
      );
    }
  } catch {}

  return [...staticPages, ...reportPages, ...categoryPages];
}
