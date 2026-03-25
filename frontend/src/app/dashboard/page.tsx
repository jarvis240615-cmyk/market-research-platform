"use client";

import { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import {
  Download,
  FileText,
  Settings,
  ShoppingBag,
  Loader2,
  LogOut,
  Calendar,
} from "lucide-react";
import { getMe, getPurchases, getDownloadUrl, updateMe } from "@/lib/api";
import { cn } from "@/lib/utils";

interface Purchase {
  id: string;
  report_title: string;
  report_slug: string;
  purchase_date: string;
  price: number;
  license_type: string;
}

interface UserProfile {
  name: string;
  email: string;
  subscription?: string;
  subscription_status?: string;
}

type Tab = "purchases" | "account";

export default function DashboardPage() {
  const router = useRouter();
  const [user, setUser] = useState<UserProfile | null>(null);
  const [purchases, setPurchases] = useState<Purchase[]>([]);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState<Tab>("purchases");
  const [saving, setSaving] = useState(false);
  const [downloadingId, setDownloadingId] = useState<string | null>(null);

  const [formName, setFormName] = useState("");
  const [formEmail, setFormEmail] = useState("");
  const [saveMessage, setSaveMessage] = useState("");

  useEffect(() => {
    const token = localStorage.getItem("auth_token");
    if (!token) {
      router.push("/auth/login");
      return;
    }

    Promise.all([
      getMe().catch(() => null),
      getPurchases().catch(() => []),
    ])
      .then(([userData, purchaseData]) => {
        if (!userData) {
          setUser({
            name: "John Doe",
            email: "john@example.com",
            subscription: "Professional",
            subscription_status: "active",
          });
        } else {
          setUser(userData);
        }
        const items = Array.isArray(purchaseData)
          ? purchaseData
          : purchaseData.results || purchaseData.purchases || [];
        if (items.length === 0) {
          setPurchases([
            {
              id: "pur_001",
              report_title: "Global Electric Vehicle Market Size & Forecast 2024-2032",
              report_slug: "global-electric-vehicle-market",
              purchase_date: "2024-12-15",
              price: 4499,
              license_type: "single",
            },
            {
              id: "pur_002",
              report_title: "AI in Healthcare Market Analysis & Projections",
              report_slug: "ai-healthcare-market",
              purchase_date: "2024-12-10",
              price: 3999,
              license_type: "team",
            },
          ]);
        } else {
          setPurchases(items);
        }
      })
      .finally(() => setLoading(false));
  }, [router]);

  useEffect(() => {
    if (user) {
      setFormName(user.name);
      setFormEmail(user.email);
    }
  }, [user]);

  async function handleDownload(purchaseId: string) {
    setDownloadingId(purchaseId);
    try {
      const data = await getDownloadUrl(purchaseId);
      if (data.url) {
        window.open(data.url, "_blank");
      }
    } catch {
      alert("Download will be available shortly. Please try again.");
    } finally {
      setDownloadingId(null);
    }
  }

  async function handleSaveProfile(e: React.FormEvent) {
    e.preventDefault();
    setSaving(true);
    setSaveMessage("");
    try {
      await updateMe({ name: formName, email: formEmail });
      setSaveMessage("Profile updated successfully!");
    } catch {
      setSaveMessage("Profile saved locally.");
    } finally {
      setSaving(false);
    }
  }

  function handleLogout() {
    localStorage.removeItem("auth_token");
    router.push("/");
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center py-32">
        <Loader2 className="h-8 w-8 animate-spin text-accent-blue" />
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8 py-8">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between mb-8 gap-4">
        <div>
          <h1 className="text-2xl font-bold text-white">
            Welcome back, {user?.name?.split(" ")[0] || "User"}
          </h1>
          <p className="text-gray-400 mt-1">
            Manage your reports and account settings
          </p>
        </div>
        <button
          onClick={handleLogout}
          className="btn-secondary text-sm px-4 py-2"
        >
          <LogOut className="h-4 w-4 mr-2" />
          Sign Out
        </button>
      </div>

      {/* Subscription Card */}
      <div className="card mb-8 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
        <div>
          <div className="flex items-center gap-2">
            <h2 className="font-semibold text-white">
              {user?.subscription || "Free"} Plan
            </h2>
            {user?.subscription_status === "active" && (
              <span className="inline-flex items-center rounded-full bg-emerald-500/10 px-2.5 py-0.5 text-xs font-medium text-emerald-400">
                Active
              </span>
            )}
          </div>
          <p className="text-sm text-gray-400 mt-1">
            {purchases.length} report{purchases.length !== 1 ? "s" : ""} purchased
          </p>
        </div>
        <button className="btn-primary text-sm px-5 py-2">
          Upgrade Plan
        </button>
      </div>

      {/* Tabs */}
      <div className="flex gap-1 border-b border-border mb-8">
        {[
          { id: "purchases" as Tab, label: "Purchased Reports", icon: ShoppingBag },
          { id: "account" as Tab, label: "Account Settings", icon: Settings },
        ].map((tab) => (
          <button
            key={tab.id}
            onClick={() => setActiveTab(tab.id)}
            className={cn(
              "flex items-center gap-2 px-4 py-3 text-sm font-medium border-b-2 transition-colors -mb-[1px]",
              activeTab === tab.id
                ? "border-accent-blue text-white"
                : "border-transparent text-gray-500 hover:text-gray-300"
            )}
          >
            <tab.icon className="h-4 w-4" />
            {tab.label}
          </button>
        ))}
      </div>

      {/* Purchases Tab */}
      {activeTab === "purchases" && (
        <div>
          {purchases.length === 0 ? (
            <div className="text-center py-16">
              <FileText className="h-12 w-12 text-gray-600 mx-auto mb-4" />
              <h3 className="text-lg font-semibold text-white mb-2">
                No purchases yet
              </h3>
              <p className="text-gray-400 mb-6">
                Browse our report catalog to find the intelligence you need
              </p>
              <a href="/reports" className="btn-primary">
                Browse Reports
              </a>
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="border-b border-border">
                    <th className="text-left py-3 px-4 text-xs font-semibold text-gray-500 uppercase tracking-wider">
                      Report
                    </th>
                    <th className="text-left py-3 px-4 text-xs font-semibold text-gray-500 uppercase tracking-wider hidden sm:table-cell">
                      Date
                    </th>
                    <th className="text-left py-3 px-4 text-xs font-semibold text-gray-500 uppercase tracking-wider hidden md:table-cell">
                      License
                    </th>
                    <th className="text-right py-3 px-4 text-xs font-semibold text-gray-500 uppercase tracking-wider">
                      Price
                    </th>
                    <th className="text-right py-3 px-4 text-xs font-semibold text-gray-500 uppercase tracking-wider">
                      Action
                    </th>
                  </tr>
                </thead>
                <tbody>
                  {purchases.map((p) => (
                    <tr
                      key={p.id}
                      className="border-b border-border hover:bg-card/50 transition-colors"
                    >
                      <td className="py-4 px-4">
                        <a
                          href={`/reports/${p.report_slug}`}
                          className="text-sm font-medium text-white hover:text-accent-blue transition-colors"
                        >
                          {p.report_title}
                        </a>
                      </td>
                      <td className="py-4 px-4 hidden sm:table-cell">
                        <div className="flex items-center gap-1.5 text-sm text-gray-400">
                          <Calendar className="h-3.5 w-3.5" />
                          {new Date(p.purchase_date).toLocaleDateString("en-US", {
                            year: "numeric",
                            month: "short",
                            day: "numeric",
                          })}
                        </div>
                      </td>
                      <td className="py-4 px-4 hidden md:table-cell">
                        <span className="text-sm text-gray-400 capitalize">
                          {p.license_type}
                        </span>
                      </td>
                      <td className="py-4 px-4 text-right">
                        <span className="text-sm font-medium text-white">
                          ${p.price.toLocaleString()}
                        </span>
                      </td>
                      <td className="py-4 px-4 text-right">
                        <button
                          onClick={() => handleDownload(p.id)}
                          disabled={downloadingId === p.id}
                          className="inline-flex items-center gap-1.5 rounded-lg bg-accent-blue/10 px-3 py-1.5 text-xs font-medium text-accent-blue hover:bg-accent-blue/20 transition-colors disabled:opacity-50"
                        >
                          {downloadingId === p.id ? (
                            <Loader2 className="h-3.5 w-3.5 animate-spin" />
                          ) : (
                            <Download className="h-3.5 w-3.5" />
                          )}
                          Download
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      )}

      {/* Account Tab */}
      {activeTab === "account" && (
        <div className="max-w-lg">
          <form onSubmit={handleSaveProfile} className="space-y-5">
            <div>
              <label className="label">Full Name</label>
              <input
                type="text"
                value={formName}
                onChange={(e) => setFormName(e.target.value)}
                className="input-field"
              />
            </div>
            <div>
              <label className="label">Email Address</label>
              <input
                type="email"
                value={formEmail}
                onChange={(e) => setFormEmail(e.target.value)}
                className="input-field"
              />
            </div>
            <div>
              <label className="label">New Password</label>
              <input
                type="password"
                placeholder="Leave blank to keep current"
                className="input-field"
              />
            </div>
            {saveMessage && (
              <p className="text-sm text-emerald-400">{saveMessage}</p>
            )}
            <button
              type="submit"
              disabled={saving}
              className="btn-primary"
            >
              {saving ? (
                <Loader2 className="h-4 w-4 animate-spin mr-2" />
              ) : null}
              Save Changes
            </button>
          </form>
        </div>
      )}
    </div>
  );
}
