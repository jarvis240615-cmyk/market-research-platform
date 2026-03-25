"use client";

import { useState, useEffect, Suspense } from "react";
import { useSearchParams } from "next/navigation";
import Link from "next/link";
import {
  ArrowLeft,
  ShieldCheck,
  Download,
  RotateCcw,
  Loader2,
  CreditCard,
  FileText,
} from "lucide-react";
import { getReport, createCheckoutSession } from "@/lib/api";

interface Report {
  title: string;
  slug: string;
  price: number;
  pages?: number;
  industry?: string;
}

const licenseLabels: Record<string, string> = {
  single: "Single User License",
  team: "Team License (up to 5 users)",
  enterprise: "Enterprise License (unlimited users)",
};

const licenseMult: Record<string, number> = {
  single: 1,
  team: 1.5,
  enterprise: 2.5,
};

function CheckoutContent() {
  const searchParams = useSearchParams();
  const reportSlug = searchParams.get("report") || "";
  const license = searchParams.get("license") || "single";

  const [report, setReport] = useState<Report | null>(null);
  const [loading, setLoading] = useState(true);
  const [processing, setProcessing] = useState(false);

  useEffect(() => {
    if (!reportSlug) {
      setLoading(false);
      return;
    }
    getReport(reportSlug)
      .then((data) => setReport(data))
      .catch(() => {
        const prettyTitle = reportSlug
          .split("-")
          .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
          .join(" ");
        setReport({
          title: prettyTitle + " Market Research Report",
          slug: reportSlug,
          price: 4499,
          pages: 280,
          industry: "Technology",
        });
      })
      .finally(() => setLoading(false));
  }, [reportSlug]);

  async function handlePayment() {
    if (!report) return;
    setProcessing(true);
    try {
      const data = await createCheckoutSession(report.slug, license);
      if (data.url) {
        window.location.href = data.url;
        return;
      }
    } catch {}
    setProcessing(false);
    alert(
      "Payment system is being set up. Please try again later or contact support."
    );
  }

  const price = report
    ? Math.round(report.price * (licenseMult[license] || 1))
    : 0;

  if (loading) {
    return (
      <div className="flex items-center justify-center py-32">
        <Loader2 className="h-8 w-8 animate-spin text-accent-blue" />
      </div>
    );
  }

  if (!report) {
    return (
      <div className="text-center py-32">
        <h2 className="text-xl font-semibold text-white mb-4">
          No report selected
        </h2>
        <Link href="/reports" className="btn-primary">
          Browse Reports
        </Link>
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-3xl px-4 sm:px-6 lg:px-8 py-12">
      <Link
        href={`/reports/${report.slug}`}
        className="inline-flex items-center text-sm text-gray-400 hover:text-white transition-colors mb-8"
      >
        <ArrowLeft className="h-4 w-4 mr-2" />
        Back to report
      </Link>

      <h1 className="text-2xl font-bold text-white mb-8">Complete Your Purchase</h1>

      <div className="grid gap-8 md:grid-cols-5">
        {/* Order Summary */}
        <div className="md:col-span-3 card">
          <h2 className="text-lg font-semibold text-white mb-4">Order Summary</h2>

          <div className="flex items-start gap-4 p-4 rounded-lg bg-navy-900 border border-border mb-6">
            <div className="flex h-12 w-12 shrink-0 items-center justify-center rounded-lg bg-accent-blue/10">
              <FileText className="h-6 w-6 text-accent-blue" />
            </div>
            <div className="flex-1 min-w-0">
              <h3 className="font-medium text-white text-sm leading-tight">
                {report.title}
              </h3>
              <p className="text-xs text-gray-500 mt-1">
                {report.industry} {report.pages && `| ${report.pages} pages`}
              </p>
            </div>
          </div>

          <div className="space-y-3 mb-6">
            <div className="flex justify-between text-sm">
              <span className="text-gray-400">License Type</span>
              <span className="text-white font-medium">
                {licenseLabels[license] || "Single User License"}
              </span>
            </div>
            <div className="flex justify-between text-sm">
              <span className="text-gray-400">Format</span>
              <span className="text-white font-medium">PDF Digital Download</span>
            </div>
            <hr className="border-border" />
            <div className="flex justify-between">
              <span className="text-gray-400">Subtotal</span>
              <span className="text-white font-medium">
                ${price.toLocaleString()}
              </span>
            </div>
            <div className="flex justify-between text-sm">
              <span className="text-gray-400">Tax</span>
              <span className="text-white">$0.00</span>
            </div>
            <hr className="border-border" />
            <div className="flex justify-between text-lg">
              <span className="font-semibold text-white">Total</span>
              <span className="font-bold text-white">
                ${price.toLocaleString()} USD
              </span>
            </div>
          </div>

          <button
            onClick={handlePayment}
            disabled={processing}
            className="btn-primary w-full py-3.5 text-base"
          >
            {processing ? (
              <Loader2 className="h-5 w-5 animate-spin" />
            ) : (
              <>
                <CreditCard className="h-5 w-5 mr-2" />
                Proceed to Payment
              </>
            )}
          </button>
          <p className="text-xs text-gray-500 text-center mt-3">
            You will be redirected to Stripe for secure payment
          </p>
        </div>

        {/* Trust Section */}
        <div className="md:col-span-2 space-y-4">
          {[
            {
              icon: ShieldCheck,
              title: "Secure Payment",
              description:
                "256-bit SSL encryption powered by Stripe. PCI DSS compliant.",
            },
            {
              icon: Download,
              title: "Instant Download",
              description:
                "Access your report immediately after successful payment.",
            },
            {
              icon: RotateCcw,
              title: "Money-Back Guarantee",
              description:
                "Full refund within 48 hours if you are not satisfied.",
            },
          ].map((item) => (
            <div key={item.title} className="card">
              <div className="flex items-start gap-3">
                <item.icon className="h-5 w-5 text-emerald-400 shrink-0 mt-0.5" />
                <div>
                  <h3 className="text-sm font-semibold text-white">
                    {item.title}
                  </h3>
                  <p className="text-xs text-gray-400 mt-1">
                    {item.description}
                  </p>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

export default function CheckoutPage() {
  return (
    <Suspense
      fallback={
        <div className="flex items-center justify-center py-32">
          <Loader2 className="h-8 w-8 animate-spin text-accent-blue" />
        </div>
      }
    >
      <CheckoutContent />
    </Suspense>
  );
}
