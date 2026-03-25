import axios from "axios";

const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000",
  headers: {
    "Content-Type": "application/json",
  },
});

api.interceptors.request.use((config) => {
  if (typeof window !== "undefined") {
    const token = localStorage.getItem("auth_token");
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
  }
  return config;
});

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401 && typeof window !== "undefined") {
      localStorage.removeItem("auth_token");
      window.location.href = "/auth/login";
    }
    return Promise.reject(error);
  }
);

// Reports
export interface ReportParams {
  page?: number;
  limit?: number;
  category?: string;
  industry?: string;
  sort?: string;
  min_price?: number;
  max_price?: number;
  geography?: string;
  search?: string;
}

export async function getReports(params?: ReportParams) {
  const { data } = await api.get("/api/reports", { params });
  return data;
}

export async function getReport(slug: string) {
  const { data } = await api.get(`/api/reports/${slug}`);
  return data;
}

export async function getFeaturedReports() {
  const { data } = await api.get("/api/reports", {
    params: { featured: true, limit: 6 },
  });
  return data;
}

export async function getRecentReports() {
  const { data } = await api.get("/api/reports", {
    params: { sort: "newest", limit: 10 },
  });
  return data;
}

// Categories
export async function getCategories() {
  const { data } = await api.get("/api/categories");
  return data;
}

export async function getCategory(slug: string) {
  const { data } = await api.get(`/api/categories/${slug}`);
  return data;
}

// Auth
export async function login(email: string, password: string) {
  const { data } = await api.post("/api/auth/login", { email, password });
  if (data.token) {
    localStorage.setItem("auth_token", data.token);
  }
  return data;
}

export async function register(
  email: string,
  password: string,
  name: string
) {
  const { data } = await api.post("/api/auth/register", {
    email,
    password,
    name,
  });
  if (data.token) {
    localStorage.setItem("auth_token", data.token);
  }
  return data;
}

export async function getMe() {
  const { data } = await api.get("/api/auth/me");
  return data;
}

export async function updateMe(updateData: {
  name?: string;
  email?: string;
  password?: string;
}) {
  const { data } = await api.put("/api/auth/me", updateData);
  return data;
}

// Payments
export async function createCheckoutSession(
  reportId: string,
  licenseType: string
) {
  const { data } = await api.post("/api/payments/checkout", {
    report_id: reportId,
    license_type: licenseType,
  });
  return data;
}

export async function getPurchases() {
  const { data } = await api.get("/api/payments/purchases");
  return data;
}

export async function getDownloadUrl(purchaseId: string) {
  const { data } = await api.get(`/api/payments/purchases/${purchaseId}/download`);
  return data;
}

// Blog
export async function getBlogPosts(page?: number) {
  const { data } = await api.get("/api/blog", { params: { page } });
  return data;
}

export async function getBlogPost(slug: string) {
  const { data } = await api.get(`/api/blog/${slug}`);
  return data;
}

// Search
export async function searchReports(query: string) {
  const { data } = await api.get("/api/reports/search", {
    params: { q: query },
  });
  return data;
}

export default api;
