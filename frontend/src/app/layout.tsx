import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";
import Navbar from "@/components/Navbar";
import Footer from "@/components/Footer";

const inter = Inter({
  subsets: ["latin"],
  display: "swap",
  variable: "--font-inter",
});

export const metadata: Metadata = {
  title: {
    default: "MarketPulse Research - AI-Powered Market Intelligence",
    template: "%s | MarketPulse Research",
  },
  description:
    "Access 10,000+ AI-powered market research reports across 50+ industries. Get actionable intelligence at a fraction of traditional research costs.",
  keywords: [
    "market research",
    "industry reports",
    "market analysis",
    "business intelligence",
    "market forecast",
  ],
  metadataBase: new URL(
    process.env.NEXT_PUBLIC_SITE_URL || "http://localhost:3000"
  ),
  openGraph: {
    type: "website",
    siteName: "MarketPulse Research",
    title: "MarketPulse Research - AI-Powered Market Intelligence",
    description:
      "Access 10,000+ AI-powered market research reports across 50+ industries.",
  },
  twitter: {
    card: "summary_large_image",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" className={inter.variable}>
      <body className="min-h-screen bg-navy-950 text-gray-200 font-sans antialiased">
        <Navbar />
        <main className="pt-16">{children}</main>
        <Footer />
      </body>
    </html>
  );
}
