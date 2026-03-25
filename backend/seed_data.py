"""
Seed script to populate the database with initial data.
Run with: python -m seed_data
"""
import uuid
import random
from datetime import datetime, timezone, timedelta
from decimal import Decimal

from slugify import slugify

from app.database import engine, SessionLocal, Base
from app.models import User, Category, Report, UserRole, ReportStatus
from app.auth import hash_password


def seed():
    # Create all tables
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    try:
        # Check if data already exists
        existing_admin = db.query(User).filter(User.email == "admin@marketpulse.ai").first()
        if existing_admin:
            print("Seed data already exists. Skipping.")
            return

        # --- Admin User ---
        admin = User(
            email="admin@marketpulse.ai",
            hashed_password=hash_password("Admin123!"),
            full_name="Admin User",
            role=UserRole.admin,
            is_active=True,
        )
        db.add(admin)
        db.flush()
        print("Created admin user: admin@marketpulse.ai / Admin123!")

        # --- Categories ---
        categories_data = [
            {"name": "Technology", "icon_emoji": "💻", "description": "Information technology, software, hardware, semiconductors, and digital transformation market reports."},
            {"name": "Healthcare", "icon_emoji": "🏥", "description": "Pharmaceuticals, medical devices, biotechnology, digital health, and healthcare services market reports."},
            {"name": "Food & Beverage", "icon_emoji": "🍔", "description": "Food processing, beverages, nutraceuticals, organic foods, and food packaging market reports."},
            {"name": "Chemicals", "icon_emoji": "🧪", "description": "Specialty chemicals, petrochemicals, agrochemicals, polymers, and coatings market reports."},
            {"name": "Automotive", "icon_emoji": "🚗", "description": "Electric vehicles, autonomous driving, automotive components, and mobility solutions market reports."},
            {"name": "Energy & Power", "icon_emoji": "⚡", "description": "Renewable energy, oil & gas, power generation, energy storage, and smart grid market reports."},
            {"name": "Construction", "icon_emoji": "🏗️", "description": "Building materials, green construction, smart buildings, and infrastructure market reports."},
            {"name": "Consumer Goods", "icon_emoji": "🛍️", "description": "Personal care, home appliances, luxury goods, e-commerce, and retail market reports."},
            {"name": "Agriculture", "icon_emoji": "🌾", "description": "Precision agriculture, fertilizers, crop protection, animal feed, and agri-tech market reports."},
            {"name": "Financial Services", "icon_emoji": "💰", "description": "Fintech, insurance, banking, blockchain, digital payments, and wealth management market reports."},
        ]

        categories = {}
        for cat_data in categories_data:
            cat = Category(
                name=cat_data["name"],
                slug=slugify(cat_data["name"]),
                description=cat_data["description"],
                icon_emoji=cat_data["icon_emoji"],
            )
            db.add(cat)
            db.flush()
            categories[cat_data["name"]] = cat
        print(f"Created {len(categories)} categories.")

        # --- Reports ---
        reports_data = [
            # Technology
            {"title": "Artificial Intelligence in Healthcare Market", "category": "Technology", "industry": "Healthcare IT", "price": 3499, "cagr": 15.2, "base_val": 22.4, "forecast_val": 71.6},
            {"title": "Cloud Computing Market", "category": "Technology", "industry": "Cloud Services", "price": 2999, "cagr": 12.8, "base_val": 545.0, "forecast_val": 1420.0},
            {"title": "Cybersecurity Market", "category": "Technology", "industry": "Information Security", "price": 3999, "cagr": 14.5, "base_val": 190.0, "forecast_val": 560.0},
            {"title": "Internet of Things (IoT) Market", "category": "Technology", "industry": "Connected Devices", "price": 3299, "cagr": 16.1, "base_val": 310.0, "forecast_val": 1050.0},
            {"title": "Blockchain Technology Market", "category": "Technology", "industry": "Distributed Ledger", "price": 2499, "cagr": 18.4, "base_val": 12.5, "forecast_val": 48.3},
            # Healthcare
            {"title": "Telemedicine Market", "category": "Healthcare", "industry": "Digital Health", "price": 3499, "cagr": 13.7, "base_val": 87.0, "forecast_val": 260.0},
            {"title": "Medical Devices Market", "category": "Healthcare", "industry": "Medical Equipment", "price": 4499, "cagr": 8.5, "base_val": 520.0, "forecast_val": 990.0},
            {"title": "Pharmaceutical Contract Manufacturing Market", "category": "Healthcare", "industry": "Pharma CDMO", "price": 3799, "cagr": 9.2, "base_val": 145.0, "forecast_val": 295.0},
            {"title": "Wearable Medical Devices Market", "category": "Healthcare", "industry": "MedTech", "price": 2999, "cagr": 17.8, "base_val": 32.0, "forecast_val": 115.0},
            {"title": "Gene Therapy Market", "category": "Healthcare", "industry": "Biotechnology", "price": 4999, "cagr": 22.5, "base_val": 7.8, "forecast_val": 42.0},
            # Food & Beverage
            {"title": "Plant-Based Food Market", "category": "Food & Beverage", "industry": "Alternative Proteins", "price": 2499, "cagr": 11.3, "base_val": 42.0, "forecast_val": 105.0},
            {"title": "Functional Beverages Market", "category": "Food & Beverage", "industry": "Beverages", "price": 2299, "cagr": 8.9, "base_val": 128.0, "forecast_val": 258.0},
            {"title": "Organic Food Market", "category": "Food & Beverage", "industry": "Organic", "price": 1999, "cagr": 10.5, "base_val": 220.0, "forecast_val": 502.0},
            {"title": "Food Packaging Market", "category": "Food & Beverage", "industry": "Packaging", "price": 2799, "cagr": 6.2, "base_val": 355.0, "forecast_val": 575.0},
            {"title": "Nutraceuticals Market", "category": "Food & Beverage", "industry": "Health Foods", "price": 2599, "cagr": 9.8, "base_val": 410.0, "forecast_val": 870.0},
            # Chemicals
            {"title": "Specialty Chemicals Market", "category": "Chemicals", "industry": "Specialty Chemicals", "price": 3499, "cagr": 5.8, "base_val": 680.0, "forecast_val": 1060.0},
            {"title": "Green Chemicals Market", "category": "Chemicals", "industry": "Sustainable Chemistry", "price": 2999, "cagr": 12.1, "base_val": 95.0, "forecast_val": 240.0},
            {"title": "Adhesives & Sealants Market", "category": "Chemicals", "industry": "Industrial Materials", "price": 2499, "cagr": 6.5, "base_val": 62.0, "forecast_val": 100.0},
            {"title": "Water Treatment Chemicals Market", "category": "Chemicals", "industry": "Water Treatment", "price": 2799, "cagr": 7.3, "base_val": 38.0, "forecast_val": 67.0},
            {"title": "Polymer Market", "category": "Chemicals", "industry": "Polymers", "price": 3299, "cagr": 5.4, "base_val": 590.0, "forecast_val": 900.0},
            # Automotive
            {"title": "Electric Vehicle Market", "category": "Automotive", "industry": "Electric Vehicles", "price": 4499, "cagr": 18.2, "base_val": 390.0, "forecast_val": 1500.0},
            {"title": "Autonomous Vehicle Market", "category": "Automotive", "industry": "Self-Driving", "price": 4999, "cagr": 25.3, "base_val": 54.0, "forecast_val": 400.0},
            {"title": "EV Charging Infrastructure Market", "category": "Automotive", "industry": "EV Infrastructure", "price": 3499, "cagr": 22.8, "base_val": 28.0, "forecast_val": 190.0},
            {"title": "Automotive Sensors Market", "category": "Automotive", "industry": "Auto Components", "price": 2999, "cagr": 11.5, "base_val": 30.0, "forecast_val": 73.0},
            {"title": "Connected Car Market", "category": "Automotive", "industry": "Automotive IoT", "price": 3299, "cagr": 16.8, "base_val": 72.0, "forecast_val": 250.0},
            # Energy & Power
            {"title": "Solar Energy Market", "category": "Energy & Power", "industry": "Renewable Energy", "price": 3499, "cagr": 14.2, "base_val": 250.0, "forecast_val": 730.0},
            {"title": "Energy Storage Market", "category": "Energy & Power", "industry": "Battery Storage", "price": 3799, "cagr": 19.5, "base_val": 42.0, "forecast_val": 175.0},
            {"title": "Wind Energy Market", "category": "Energy & Power", "industry": "Renewable Energy", "price": 2999, "cagr": 9.8, "base_val": 110.0, "forecast_val": 232.0},
            {"title": "Hydrogen Fuel Cell Market", "category": "Energy & Power", "industry": "Hydrogen Economy", "price": 4499, "cagr": 24.1, "base_val": 5.2, "forecast_val": 35.0},
            {"title": "Smart Grid Market", "category": "Energy & Power", "industry": "Grid Technology", "price": 3299, "cagr": 10.5, "base_val": 48.0, "forecast_val": 108.0},
            # Construction
            {"title": "Green Building Materials Market", "category": "Construction", "industry": "Sustainable Construction", "price": 2499, "cagr": 11.8, "base_val": 320.0, "forecast_val": 780.0},
            {"title": "Smart Building Market", "category": "Construction", "industry": "Building Automation", "price": 2999, "cagr": 13.4, "base_val": 82.0, "forecast_val": 225.0},
            {"title": "Prefabricated Construction Market", "category": "Construction", "industry": "Modular Building", "price": 2299, "cagr": 8.2, "base_val": 140.0, "forecast_val": 265.0},
            {"title": "Construction Equipment Market", "category": "Construction", "industry": "Heavy Equipment", "price": 3499, "cagr": 6.5, "base_val": 195.0, "forecast_val": 315.0},
            {"title": "3D Printing in Construction Market", "category": "Construction", "industry": "Additive Manufacturing", "price": 3999, "cagr": 28.5, "base_val": 1.8, "forecast_val": 18.0},
            # Consumer Goods
            {"title": "Personal Care Market", "category": "Consumer Goods", "industry": "Beauty & Personal Care", "price": 2499, "cagr": 7.5, "base_val": 540.0, "forecast_val": 960.0},
            {"title": "Smart Home Market", "category": "Consumer Goods", "industry": "Home Automation", "price": 2999, "cagr": 14.8, "base_val": 120.0, "forecast_val": 370.0},
            {"title": "E-Commerce Market", "category": "Consumer Goods", "industry": "Online Retail", "price": 3499, "cagr": 11.2, "base_val": 6300.0, "forecast_val": 14800.0},
            {"title": "Luxury Goods Market", "category": "Consumer Goods", "industry": "Premium Products", "price": 4499, "cagr": 6.8, "base_val": 380.0, "forecast_val": 630.0},
            {"title": "Pet Care Market", "category": "Consumer Goods", "industry": "Animal Care", "price": 1999, "cagr": 9.5, "base_val": 260.0, "forecast_val": 545.0},
            # Agriculture
            {"title": "Precision Agriculture Market", "category": "Agriculture", "industry": "AgriTech", "price": 2999, "cagr": 13.5, "base_val": 10.2, "forecast_val": 29.0},
            {"title": "Biopesticides Market", "category": "Agriculture", "industry": "Crop Protection", "price": 2499, "cagr": 11.8, "base_val": 6.5, "forecast_val": 16.0},
            {"title": "Vertical Farming Market", "category": "Agriculture", "industry": "Indoor Farming", "price": 2799, "cagr": 19.2, "base_val": 5.8, "forecast_val": 24.0},
            {"title": "Agricultural Drones Market", "category": "Agriculture", "industry": "Farm Technology", "price": 2299, "cagr": 22.0, "base_val": 2.4, "forecast_val": 15.0},
            {"title": "Animal Feed Additives Market", "category": "Agriculture", "industry": "Animal Nutrition", "price": 2599, "cagr": 7.2, "base_val": 42.0, "forecast_val": 72.0},
            # Financial Services
            {"title": "Digital Payments Market", "category": "Financial Services", "industry": "Fintech", "price": 3499, "cagr": 15.8, "base_val": 110.0, "forecast_val": 365.0},
            {"title": "Insurtech Market", "category": "Financial Services", "industry": "Insurance Technology", "price": 2999, "cagr": 17.5, "base_val": 8.5, "forecast_val": 32.0},
            {"title": "Wealth Management Platform Market", "category": "Financial Services", "industry": "WealthTech", "price": 3799, "cagr": 13.2, "base_val": 4.8, "forecast_val": 13.5},
            {"title": "RegTech Market", "category": "Financial Services", "industry": "Regulatory Technology", "price": 2999, "cagr": 16.2, "base_val": 12.0, "forecast_val": 42.0},
            {"title": "Embedded Finance Market", "category": "Financial Services", "industry": "Fintech", "price": 3499, "cagr": 21.5, "base_val": 65.0, "forecast_val": 315.0},
        ]

        for i, report_data in enumerate(reports_data):
            cat = categories[report_data["category"]]
            title = report_data["title"]
            slug = slugify(title)

            report = Report(
                title=title,
                slug=slug,
                short_description=f"The global {title.lower()} is projected to grow from USD {report_data['base_val']}B in 2025 to USD {report_data['forecast_val']}B by 2033, at a CAGR of {report_data['cagr']}%.",
                full_description=f"Comprehensive analysis of the {title.lower()} covering market size, share, trends, growth drivers, competitive landscape, segmentation, and regional analysis from 2025 to 2033. This report provides actionable insights for stakeholders including manufacturers, investors, and policymakers.",
                category_id=cat.id,
                industry=report_data["industry"],
                geography="Global",
                price=Decimal(str(report_data["price"])),
                pages=random.randint(150, 350),
                published_year=2026,
                cagr=report_data["cagr"],
                base_year_value=Decimal(str(report_data["base_val"])),
                forecast_year_value=Decimal(str(report_data["forecast_val"])),
                base_year=2025,
                forecast_year=2033,
                status=ReportStatus.published,
                meta_title=f"{title} Size, Share & Forecast (2025-2033)",
                meta_description=f"The global {title.lower()} is projected to grow from USD {report_data['base_val']}B to USD {report_data['forecast_val']}B at {report_data['cagr']}% CAGR. Comprehensive market research report.",
                keywords=[title.lower(), report_data["industry"].lower(), "market research", "market size", "market forecast"],
                view_count=random.randint(50, 5000),
                purchase_count=random.randint(5, 200),
                published_at=datetime.now(timezone.utc) - timedelta(days=random.randint(1, 90)),
            )
            db.add(report)

        db.commit()
        print(f"Created {len(reports_data)} sample reports.")
        print("\nSeed completed successfully!")

    except Exception as e:
        db.rollback()
        print(f"Seed failed: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed()
