import Link from "next/link";
import { BarChart3, Mail, MapPin, Phone } from "lucide-react";

const quickLinks = [
  { href: "/reports", label: "All Reports" },
  { href: "/blog", label: "Blog & Insights" },
  { href: "/auth/register", label: "Create Account" },
  { href: "/dashboard", label: "My Dashboard" },
];

const industries = [
  { href: "/industries/healthcare", label: "Healthcare" },
  { href: "/industries/technology", label: "Technology" },
  { href: "/industries/energy", label: "Energy & Power" },
  { href: "/industries/automotive", label: "Automotive" },
  { href: "/industries/food-beverage", label: "Food & Beverage" },
  { href: "/industries/chemicals", label: "Chemicals & Materials" },
];

export default function Footer() {
  return (
    <footer className="bg-navy-950 border-t border-border">
      <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-16">
        <div className="grid grid-cols-1 gap-10 md:grid-cols-2 lg:grid-cols-4">
          <div>
            <Link href="/" className="flex items-center gap-2 mb-4">
              <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-gradient-to-br from-accent-blue to-blue-400">
                <BarChart3 className="h-5 w-5 text-white" />
              </div>
              <span className="text-xl font-bold text-white">
                Market<span className="text-accent-blue">Pulse</span>
              </span>
            </Link>
            <p className="text-sm text-gray-400 leading-relaxed">
              AI-powered market research reports delivering actionable intelligence
              across 50+ industries. Trusted by 5,000+ companies worldwide.
            </p>
          </div>

          <div>
            <h3 className="text-sm font-semibold uppercase tracking-wider text-white mb-4">
              Quick Links
            </h3>
            <ul className="space-y-3">
              {quickLinks.map((link) => (
                <li key={link.href}>
                  <Link
                    href={link.href}
                    className="text-sm text-gray-400 hover:text-accent-blue transition-colors"
                  >
                    {link.label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          <div>
            <h3 className="text-sm font-semibold uppercase tracking-wider text-white mb-4">
              Industries
            </h3>
            <ul className="space-y-3">
              {industries.map((link) => (
                <li key={link.href}>
                  <Link
                    href={link.href}
                    className="text-sm text-gray-400 hover:text-accent-blue transition-colors"
                  >
                    {link.label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          <div>
            <h3 className="text-sm font-semibold uppercase tracking-wider text-white mb-4">
              Contact
            </h3>
            <ul className="space-y-3">
              <li className="flex items-start gap-3">
                <Mail className="h-4 w-4 text-gray-500 mt-0.5 shrink-0" />
                <span className="text-sm text-gray-400">info@marketpulse.com</span>
              </li>
              <li className="flex items-start gap-3">
                <Phone className="h-4 w-4 text-gray-500 mt-0.5 shrink-0" />
                <span className="text-sm text-gray-400">+1 (555) 123-4567</span>
              </li>
              <li className="flex items-start gap-3">
                <MapPin className="h-4 w-4 text-gray-500 mt-0.5 shrink-0" />
                <span className="text-sm text-gray-400">
                  350 Fifth Avenue, Suite 7820
                  <br />
                  New York, NY 10118
                </span>
              </li>
            </ul>
          </div>
        </div>

        <div className="mt-12 pt-8 border-t border-border flex flex-col sm:flex-row items-center justify-between gap-4">
          <p className="text-sm text-gray-500">
            &copy; {new Date().getFullYear()} MarketPulse Research. All rights reserved.
          </p>
          <div className="flex items-center gap-6">
            <Link
              href="#"
              className="text-sm text-gray-500 hover:text-gray-300 transition-colors"
            >
              Privacy Policy
            </Link>
            <Link
              href="#"
              className="text-sm text-gray-500 hover:text-gray-300 transition-colors"
            >
              Terms of Service
            </Link>
            <Link
              href="#"
              className="text-sm text-gray-500 hover:text-gray-300 transition-colors"
            >
              Refund Policy
            </Link>
          </div>
        </div>
      </div>
    </footer>
  );
}
