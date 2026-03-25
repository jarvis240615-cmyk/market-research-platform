import uuid
import enum
from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    Column, String, Text, Boolean, Integer, Float, DateTime,
    ForeignKey, Numeric, Enum, ARRAY, func,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database import Base


# --- Enums ---

class UserRole(str, enum.Enum):
    admin = "admin"
    user = "user"
    enterprise = "enterprise"


class ReportStatus(str, enum.Enum):
    draft = "draft"
    generating = "generating"
    generated = "generated"
    published = "published"
    failed = "failed"


class LicenseType(str, enum.Enum):
    single = "single"
    enterprise = "enterprise"


class SubscriptionPlan(str, enum.Enum):
    basic = "basic"
    professional = "professional"
    enterprise = "enterprise"


class SubscriptionStatus(str, enum.Enum):
    active = "active"
    canceled = "canceled"
    past_due = "past_due"


class PipelineStatus(str, enum.Enum):
    queued = "queued"
    running = "running"
    completed = "completed"
    failed = "failed"


# --- Models ---

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=True)
    role = Column(Enum(UserRole), default=UserRole.user, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    purchases = relationship("Purchase", back_populates="user", lazy="dynamic")
    subscriptions = relationship("Subscription", back_populates="user", lazy="dynamic")


class Category(Base):
    __tablename__ = "categories"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), nullable=False, unique=True)
    slug = Column(String(255), nullable=False, unique=True, index=True)
    description = Column(Text, nullable=True)
    icon_emoji = Column(String(10), nullable=True)
    parent_id = Column(UUID(as_uuid=True), ForeignKey("categories.id"), nullable=True)

    parent = relationship("Category", remote_side="Category.id", backref="children")
    reports = relationship("Report", back_populates="category", lazy="dynamic")


class Report(Base):
    __tablename__ = "reports"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String(500), nullable=False)
    slug = Column(String(500), nullable=False, unique=True, index=True)
    short_description = Column(Text, nullable=True)
    full_description = Column(Text, nullable=True)
    category_id = Column(UUID(as_uuid=True), ForeignKey("categories.id"), nullable=True)
    industry = Column(String(255), nullable=True)
    geography = Column(String(255), nullable=True, default="Global")

    price = Column(Numeric(10, 2), nullable=False, default=2999.00)
    pages = Column(Integer, nullable=True)
    published_year = Column(Integer, nullable=True)

    cagr = Column(Float, nullable=True)
    base_year_value = Column(Numeric(14, 2), nullable=True)
    forecast_year_value = Column(Numeric(14, 2), nullable=True)
    base_year = Column(Integer, nullable=True)
    forecast_year = Column(Integer, nullable=True)

    status = Column(Enum(ReportStatus), default=ReportStatus.draft, nullable=False, index=True)

    sample_pdf_key = Column(String(500), nullable=True)
    full_pdf_key = Column(String(500), nullable=True)
    cover_image_key = Column(String(500), nullable=True)

    meta_title = Column(String(500), nullable=True)
    meta_description = Column(Text, nullable=True)
    keywords = Column(ARRAY(String), nullable=True)

    view_count = Column(Integer, default=0, nullable=False)
    purchase_count = Column(Integer, default=0, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    published_at = Column(DateTime(timezone=True), nullable=True)

    category = relationship("Category", back_populates="reports")
    purchases = relationship("Purchase", back_populates="report", lazy="dynamic")
    pipeline_jobs = relationship("PipelineJob", back_populates="report", lazy="dynamic")
    blog_posts = relationship("BlogPost", back_populates="report", lazy="dynamic")


class Purchase(Base):
    __tablename__ = "purchases"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    report_id = Column(UUID(as_uuid=True), ForeignKey("reports.id"), nullable=False)

    stripe_payment_intent_id = Column(String(255), nullable=True)
    stripe_session_id = Column(String(255), nullable=True)
    amount_paid = Column(Numeric(10, 2), nullable=False)
    currency = Column(String(10), default="usd", nullable=False)
    license_type = Column(Enum(LicenseType), default=LicenseType.single, nullable=False)

    download_count = Column(Integer, default=0, nullable=False)
    max_downloads = Column(Integer, default=5, nullable=False)
    expires_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    download_url_generated_at = Column(DateTime(timezone=True), nullable=True)

    user = relationship("User", back_populates="purchases")
    report = relationship("Report", back_populates="purchases")


class Subscription(Base):
    __tablename__ = "subscriptions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)

    stripe_subscription_id = Column(String(255), nullable=True)
    stripe_customer_id = Column(String(255), nullable=True)
    plan = Column(Enum(SubscriptionPlan), nullable=False)
    status = Column(Enum(SubscriptionStatus), default=SubscriptionStatus.active, nullable=False)

    reports_downloaded_this_month = Column(Integer, default=0, nullable=False)
    monthly_limit = Column(Integer, default=10, nullable=False)

    current_period_start = Column(DateTime(timezone=True), nullable=True)
    current_period_end = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    user = relationship("User", back_populates="subscriptions")


class PipelineJob(Base):
    __tablename__ = "pipeline_jobs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    report_id = Column(UUID(as_uuid=True), ForeignKey("reports.id"), nullable=False)

    status = Column(Enum(PipelineStatus), default=PipelineStatus.queued, nullable=False, index=True)
    stage = Column(String(50), nullable=True)
    progress = Column(Integer, default=0, nullable=False)
    error_message = Column(Text, nullable=True)

    started_at = Column(DateTime(timezone=True), nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    celery_task_id = Column(String(255), nullable=True)

    report = relationship("Report", back_populates="pipeline_jobs")


class BlogPost(Base):
    __tablename__ = "blog_posts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String(500), nullable=False)
    slug = Column(String(500), nullable=False, unique=True, index=True)
    content = Column(Text, nullable=True)
    report_id = Column(UUID(as_uuid=True), ForeignKey("reports.id"), nullable=True)

    meta_title = Column(String(500), nullable=True)
    meta_description = Column(Text, nullable=True)

    published = Column(Boolean, default=False, nullable=False)
    published_at = Column(DateTime(timezone=True), nullable=True)
    view_count = Column(Integer, default=0, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    report = relationship("Report", back_populates="blog_posts")
