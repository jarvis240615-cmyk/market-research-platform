import uuid
from datetime import datetime
from decimal import Decimal
from typing import Optional, List
from pydantic import BaseModel, EmailStr, Field, ConfigDict


# --- Auth / User Schemas ---

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    full_name: Optional[str] = None


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    email: str
    full_name: Optional[str] = None
    role: str
    is_active: bool
    created_at: datetime
    updated_at: datetime


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    user_id: Optional[str] = None


# --- Category Schemas ---

class CategoryCreate(BaseModel):
    name: str
    slug: str
    description: Optional[str] = None
    icon_emoji: Optional[str] = None
    parent_id: Optional[uuid.UUID] = None


class CategoryUpdate(BaseModel):
    name: Optional[str] = None
    slug: Optional[str] = None
    description: Optional[str] = None
    icon_emoji: Optional[str] = None
    parent_id: Optional[uuid.UUID] = None


class CategoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    name: str
    slug: str
    description: Optional[str] = None
    icon_emoji: Optional[str] = None
    parent_id: Optional[uuid.UUID] = None


class CategoryWithChildren(CategoryResponse):
    children: List[CategoryResponse] = []
    report_count: int = 0


# --- Report Schemas ---

class ReportCreate(BaseModel):
    title: str
    slug: str
    short_description: Optional[str] = None
    full_description: Optional[str] = None
    category_id: Optional[uuid.UUID] = None
    industry: Optional[str] = None
    geography: Optional[str] = "Global"
    price: Decimal = Decimal("2999.00")
    pages: Optional[int] = None
    published_year: Optional[int] = None
    cagr: Optional[float] = None
    base_year_value: Optional[Decimal] = None
    forecast_year_value: Optional[Decimal] = None
    base_year: Optional[int] = None
    forecast_year: Optional[int] = None
    meta_title: Optional[str] = None
    meta_description: Optional[str] = None
    keywords: Optional[List[str]] = None


class ReportUpdate(BaseModel):
    title: Optional[str] = None
    slug: Optional[str] = None
    short_description: Optional[str] = None
    full_description: Optional[str] = None
    category_id: Optional[uuid.UUID] = None
    industry: Optional[str] = None
    geography: Optional[str] = None
    price: Optional[Decimal] = None
    pages: Optional[int] = None
    published_year: Optional[int] = None
    cagr: Optional[float] = None
    base_year_value: Optional[Decimal] = None
    forecast_year_value: Optional[Decimal] = None
    base_year: Optional[int] = None
    forecast_year: Optional[int] = None
    status: Optional[str] = None
    sample_pdf_key: Optional[str] = None
    full_pdf_key: Optional[str] = None
    cover_image_key: Optional[str] = None
    meta_title: Optional[str] = None
    meta_description: Optional[str] = None
    keywords: Optional[List[str]] = None


class ReportResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    title: str
    slug: str
    short_description: Optional[str] = None
    category_id: Optional[uuid.UUID] = None
    industry: Optional[str] = None
    geography: Optional[str] = None
    price: Decimal
    pages: Optional[int] = None
    published_year: Optional[int] = None
    cagr: Optional[float] = None
    base_year_value: Optional[Decimal] = None
    forecast_year_value: Optional[Decimal] = None
    base_year: Optional[int] = None
    forecast_year: Optional[int] = None
    status: str
    cover_image_key: Optional[str] = None
    meta_title: Optional[str] = None
    meta_description: Optional[str] = None
    keywords: Optional[List[str]] = None
    view_count: int = 0
    purchase_count: int = 0
    created_at: datetime
    published_at: Optional[datetime] = None


class ReportDetailResponse(ReportResponse):
    full_description: Optional[str] = None
    sample_pdf_key: Optional[str] = None
    updated_at: datetime
    category: Optional[CategoryResponse] = None


class ReportFilter(BaseModel):
    category_slug: Optional[str] = None
    industry: Optional[str] = None
    price_min: Optional[Decimal] = None
    price_max: Optional[Decimal] = None
    search: Optional[str] = None
    status: Optional[str] = None


# --- Pagination ---

class PaginationParams(BaseModel):
    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=20, ge=1, le=100)


class PaginatedResponse(BaseModel):
    items: List = []
    total: int = 0
    page: int = 1
    page_size: int = 20
    total_pages: int = 0


# --- Purchase Schemas ---

class CheckoutSessionCreate(BaseModel):
    report_id: uuid.UUID
    license_type: str = "single"


class SubscriptionCreate(BaseModel):
    plan: str  # basic, professional, enterprise


class PurchaseResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    user_id: uuid.UUID
    report_id: uuid.UUID
    amount_paid: Decimal
    currency: str
    license_type: str
    download_count: int
    max_downloads: int
    expires_at: Optional[datetime] = None
    created_at: datetime


class SubscriptionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    user_id: uuid.UUID
    stripe_subscription_id: Optional[str] = None
    plan: str
    status: str
    reports_downloaded_this_month: int
    monthly_limit: int
    current_period_start: Optional[datetime] = None
    current_period_end: Optional[datetime] = None
    created_at: datetime


# --- Pipeline Schemas ---

class PipelineGenerateRequest(BaseModel):
    report_id: uuid.UUID


class BulkGenerateRequest(BaseModel):
    topics: List[str]
    category_id: Optional[uuid.UUID] = None
    industry: Optional[str] = None


class PipelineJobResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    report_id: uuid.UUID
    status: str
    stage: Optional[str] = None
    progress: int
    error_message: Optional[str] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    created_at: datetime
    celery_task_id: Optional[str] = None


class PipelineStatsResponse(BaseModel):
    total_reports: int
    pending_jobs: int
    failed_today: int
    completed_today: int


# --- Blog Schemas ---

class BlogPostCreate(BaseModel):
    title: str
    slug: str
    content: Optional[str] = None
    report_id: Optional[uuid.UUID] = None
    meta_title: Optional[str] = None
    meta_description: Optional[str] = None
    published: bool = False


class BlogPostResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    title: str
    slug: str
    content: Optional[str] = None
    report_id: Optional[uuid.UUID] = None
    meta_title: Optional[str] = None
    meta_description: Optional[str] = None
    published: bool
    published_at: Optional[datetime] = None
    view_count: int = 0
    created_at: datetime


# --- Admin Schemas ---

class AdminDashboardResponse(BaseModel):
    total_revenue: Decimal = Decimal("0")
    total_reports: int = 0
    published_reports: int = 0
    total_users: int = 0
    recent_purchases: List[PurchaseResponse] = []


class RevenueStatsResponse(BaseModel):
    total_revenue: Decimal = Decimal("0")
    monthly_revenue: Decimal = Decimal("0")
    total_purchases: int = 0
    average_order_value: Decimal = Decimal("0")
