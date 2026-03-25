# MarketPulse Research Platform

AI-powered market research report platform — a full-stack monorepo with automated report generation, Stripe payments, and SEO optimization.

## Architecture

```
market-research/
├── backend/          # FastAPI + SQLAlchemy + Celery
├── frontend/         # Next.js 14 (App Router + Tailwind + shadcn/ui)
├── ai-pipeline/      # Report generation engine (Claude + matplotlib + WeasyPrint)
├── docker-compose.yml
└── .env
```

### Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend API** | FastAPI, SQLAlchemy, Pydantic v2 |
| **Database** | PostgreSQL 16 |
| **Cache/Queue** | Redis 7, Celery 5.4 |
| **Frontend** | Next.js 14, TypeScript, Tailwind CSS |
| **AI** | Anthropic Claude, OpenAI |
| **Payments** | Stripe (Checkout Sessions + Subscriptions) |
| **Storage** | Cloudflare R2 (S3-compatible) |
| **Email** | Resend |
| **PDF** | WeasyPrint, matplotlib |
| **Monitoring** | Flower (Celery) |

## Quick Start

### Prerequisites

- Docker & Docker Compose
- Node.js 20+ (for local frontend dev)
- Python 3.12+ (for local backend dev)

### 1. Clone and configure

```bash
git clone <repo-url> market-research
cd market-research
cp .env.example .env  # Edit with your API keys
```

### 2. Start with Docker Compose

```bash
docker-compose up --build
```

This starts all services:

| Service | URL |
|---------|-----|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| API Docs | http://localhost:8000/docs |
| Flower (Celery monitoring) | http://localhost:5555 |

### 3. Run database migrations

```bash
docker-compose exec backend alembic upgrade head
```

### 4. Seed the database

```bash
docker-compose exec backend python -m seed_data
```

This creates:
- **10 categories**: Technology, Healthcare, Food & Beverage, Chemicals, Automotive, Energy & Power, Construction, Consumer Goods, Agriculture, Financial Services
- **50 sample reports** with realistic titles, prices ($999–$4,999), and CAGR values
- **Admin user**: `admin@marketpulse.ai` / `Admin123!`

## Local Development

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Start FastAPI
uvicorn app.main:app --reload --port 8000

# Start Celery worker (separate terminal)
celery -A app.celery_app worker --loglevel=info

# Start Celery beat (separate terminal)
celery -A app.celery_app beat --loglevel=info
```

### Frontend

```bash
cd frontend
npm install
cp .env.local.example .env.local  # Edit API URL if needed
npm run dev
```

### Database Migrations

```bash
cd backend

# Generate a new migration after model changes
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head
```

## API Endpoints

### Public
- `GET /health` — Health check
- `GET /reports` — Paginated report catalog (filters: category, industry, price_min, price_max, search)
- `GET /reports/featured` — Top 12 reports by purchases
- `GET /reports/recent` — Latest 20 published reports
- `GET /reports/{slug}` — Report detail
- `GET /reports/{slug}/sample` — Download sample PDF
- `GET /categories` — All categories with report counts
- `GET /categories/{slug}` — Category with paginated reports
- `GET /seo/sitemap.xml` — Auto-generated sitemap
- `GET /seo/robots.txt` — Robots.txt
- `GET /seo/blog` — Blog posts
- `GET /seo/blog/{slug}` — Blog post detail

### Authenticated
- `POST /auth/register` — Register
- `POST /auth/login` — Login (returns JWT)
- `GET /auth/me` — Current user profile
- `PUT /auth/me` — Update profile
- `POST /payments/checkout-session` — Create Stripe checkout
- `POST /payments/subscription` — Create subscription
- `GET /payments/purchases` — User's purchases
- `GET /payments/download/{purchase_id}` — Download purchased report

### Admin Only
- `GET /admin/dashboard` — Dashboard stats
- `GET /admin/reports` — All reports with status
- `POST /admin/reports/bulk-generate` — Queue bulk report generation
- `GET /admin/users` — All users
- `GET /admin/revenue` — Revenue stats
- `POST /pipeline/generate` — Queue report generation
- `GET /pipeline/jobs` — Pipeline job list
- `GET /pipeline/jobs/{id}` — Job status
- `POST /pipeline/jobs/{id}/retry` — Retry failed job
- `GET /pipeline/stats` — Pipeline stats

### Webhooks
- `POST /payments/webhook` — Stripe webhook handler

## AI Report Pipeline

The report generation pipeline runs as Celery tasks through 7 stages:

1. **Scope** — Claude defines market segments, geographies, and competitors
2. **Data Gathering** — Fetches public data sources (World Bank, news APIs)
3. **Writing** — Claude writes all report sections (executive summary, market overview, segmentation, regional analysis, competitive landscape, company profiles, trends)
4. **Charts** — matplotlib generates professional charts (market size, segmentation pie, CAGR comparison, regional breakdown)
5. **PDF Assembly** — WeasyPrint converts HTML template to branded PDF
6. **Quality Check** — Claude reviews for consistency and accuracy
7. **Publish** — Uploads to R2 storage and sets report status to published

## Environment Variables

See `.env.example` for all required variables. Key ones:

| Variable | Description |
|----------|-------------|
| `DATABASE_URL` | PostgreSQL connection string |
| `REDIS_URL` | Redis connection string |
| `SECRET_KEY` | JWT signing key |
| `STRIPE_SECRET_KEY` | Stripe secret key |
| `STRIPE_WEBHOOK_SECRET` | Stripe webhook signing secret |
| `ANTHROPIC_API_KEY` | Claude API key |
| `R2_*` | Cloudflare R2 storage credentials |
| `RESEND_API_KEY` | Resend email API key |

## Project Structure Details

### Backend
```
backend/
├── app/
│   ├── main.py          # FastAPI app entry point
│   ├── config.py         # Settings from environment
│   ├── database.py       # SQLAlchemy setup
│   ├── models.py         # All database models
│   ├── schemas.py        # Pydantic request/response schemas
│   ├── auth.py           # JWT + password hashing
│   ├── celery_app.py     # Celery configuration
│   ├── routers/          # API route handlers
│   ├── services/         # Storage (R2), Email (Resend)
│   └── tasks/            # Celery tasks (pipeline, SEO)
├── alembic/              # Database migrations
├── seed_data.py          # Database seeder
├── Dockerfile
└── requirements.txt
```

### Frontend
```
frontend/
├── src/
│   ├── app/              # Next.js App Router pages
│   │   ├── page.tsx      # Homepage
│   │   ├── reports/      # Report catalog + detail
│   │   ├── industries/   # Industry pages
│   │   ├── checkout/     # Stripe checkout
│   │   ├── dashboard/    # User dashboard
│   │   ├── auth/         # Login + Register
│   │   ├── blog/         # Blog listing + detail
│   │   ├── sitemap.ts    # Dynamic sitemap
│   │   └── robots.ts     # Robots.txt
│   ├── components/       # Shared UI components
│   └── lib/              # API client + utilities
├── Dockerfile
└── package.json
```

### AI Pipeline
```
ai-pipeline/
├── report_writer.py      # Claude-powered section writers
├── chart_generator.py    # matplotlib chart generators
└── pdf_builder.py        # WeasyPrint HTML→PDF builder
```

## License

Proprietary. All rights reserved.
