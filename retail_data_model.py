# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "marimo",
#     "pydantic>=2.0",
#     "faker>=20.0",
#     "pandas>=2.0",
#     "numpy>=1.24",
#     "scikit-learn>=1.3",
#     "matplotlib>=3.7",
# ]
# ///

import marimo

__generated_with = "0.23.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    mo.md(
        """
        # Retail Store Synthetic Data Generator

        This notebook defines Pydantic data models for a boutique gift shop and generates
        realistic synthetic data using the Faker library. The data is designed for dashboard
        analytics and visualization.

        **Store Profile:** A curated boutique gift shop selling snacks, pantry items, local coffee,
        personal care products, stationery, journals, decor/gifts, and seasonal items.
        """
    )
    return (mo,)


@app.cell
def _():
    from datetime import date, datetime, time, timedelta
    from decimal import Decimal
    from enum import Enum
    from typing import Optional

    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    from faker import Faker
    from pydantic import BaseModel, Field, computed_field, field_validator
    from sklearn.mixture import GaussianMixture

    fake = Faker()
    Faker.seed(42)
    np.random.seed(42)
    return (
        BaseModel,
        Enum,
        Field,
        GaussianMixture,
        Optional,
        date,
        fake,
        field_validator,
        np,
        pd,
        plt,
        time,
        timedelta,
    )


@app.cell
def _(Enum):
    class ItemCategory(str, Enum):
        SNACKS_AND_TREATS = "Snacks & Treats"
        PANTRY_BASICS = "Pantry Basics"
        LOCAL_COFFEE = "Local Coffee"
        PERSONAL_CARE = "Personal Care"
        STATIONERY = "Stationery"
        JOURNALS_AND_PLANNERS = "Journals & Planners"
        DECOR_AND_GIFTS = "Decor & Gifts"
        SEASONAL_FINDS = "Seasonal Finds"

    class PaymentMethod(str, Enum):
        CREDIT_CARD = "Credit Card"
        DEBIT_CARD = "Debit Card"
        CASH = "Cash"
        MOBILE_PAY = "Mobile Pay"
        GIFT_CARD = "Gift Card"

    class AgeDemographic(str, Enum):
        GEN_Z = "18-27"
        YOUNG_MILLENNIAL = "28-35"
        OLDER_MILLENNIAL = "36-43"
        GEN_X = "44-59"
        BOOMER = "60+"
        ALL_AGES = "All Ages"

    return AgeDemographic, ItemCategory, PaymentMethod


@app.cell
def _(ItemCategory, pd):
    ITEM_CATALOG = [
        # Snacks & Treats - current $2-5, previous ~$1-2 lower
        {"product_id": "SNK-001", "name": "Artisan Chocolate Bar", "category": ItemCategory.SNACKS_AND_TREATS, "current_price": 4.50, "previous_price": 3.25, "current_wholesale_price": 2.25, "previous_wholesale_price": 3.50, "retail_price_updated": "2025-03-15", "wholesale_price_updated": "2025-01-10"},
        {"product_id": "SNK-002", "name": "Trail Mix Pouch", "category": ItemCategory.SNACKS_AND_TREATS, "current_price": 3.75, "previous_price": 2.50, "current_wholesale_price": 1.80, "previous_wholesale_price": 3.00, "retail_price_updated": "2025-04-01", "wholesale_price_updated": "2025-02-20"},
        {"product_id": "SNK-003", "name": "Honey Roasted Almonds", "category": ItemCategory.SNACKS_AND_TREATS, "current_price": 4.25, "previous_price": 2.75, "current_wholesale_price": 2.00, "previous_wholesale_price": 3.25, "retail_price_updated": "2025-05-10", "wholesale_price_updated": "2025-03-01"},
        {"product_id": "SNK-004", "name": "Sea Salt Caramels", "category": ItemCategory.SNACKS_AND_TREATS, "current_price": 5.00, "previous_price": 3.50, "current_wholesale_price": 2.40, "previous_wholesale_price": 3.75, "retail_price_updated": "2025-02-28", "wholesale_price_updated": "2025-01-15"},
        {"product_id": "SNK-005", "name": "Dried Mango Slices", "category": ItemCategory.SNACKS_AND_TREATS, "current_price": 3.50, "previous_price": 2.25, "current_wholesale_price": 1.65, "previous_wholesale_price": 2.80, "retail_price_updated": "2025-06-01", "wholesale_price_updated": "2025-04-15"},
        {"product_id": "SNK-006", "name": "Granola Bites", "category": ItemCategory.SNACKS_AND_TREATS, "current_price": 2.75, "previous_price": 1.50, "current_wholesale_price": 1.30, "previous_wholesale_price": 2.50, "retail_price_updated": "2025-03-20", "wholesale_price_updated": "2025-02-01"},
        {"product_id": "SNK-007", "name": "Dark Chocolate Pretzels", "category": ItemCategory.SNACKS_AND_TREATS, "current_price": 4.00, "previous_price": 2.75, "current_wholesale_price": 1.90, "previous_wholesale_price": 3.10, "retail_price_updated": "2025-04-15", "wholesale_price_updated": "2025-03-10"},
        # Pantry Basics - current $5-9, previous ~$2-3 lower
        {"product_id": "PNT-001", "name": "Organic Olive Oil", "category": ItemCategory.PANTRY_BASICS, "current_price": 8.50, "previous_price": 6.00, "current_wholesale_price": 4.25, "previous_wholesale_price": 5.50, "retail_price_updated": "2025-04-01", "wholesale_price_updated": "2025-02-15"},
        {"product_id": "PNT-002", "name": "Wildflower Honey", "category": ItemCategory.PANTRY_BASICS, "current_price": 7.25, "previous_price": 4.75, "current_wholesale_price": 3.50, "previous_wholesale_price": 4.80, "retail_price_updated": "2025-03-10", "wholesale_price_updated": "2025-01-20"},
        {"product_id": "PNT-003", "name": "Artisan Pasta", "category": ItemCategory.PANTRY_BASICS, "current_price": 6.00, "previous_price": 3.75, "current_wholesale_price": 2.80, "previous_wholesale_price": 4.25, "retail_price_updated": "2025-05-20", "wholesale_price_updated": "2025-03-15"},
        {"product_id": "PNT-004", "name": "Spice Blend Set", "category": ItemCategory.PANTRY_BASICS, "current_price": 8.75, "previous_price": 6.25, "current_wholesale_price": 4.10, "previous_wholesale_price": 5.75, "retail_price_updated": "2025-02-01", "wholesale_price_updated": "2025-01-05"},
        {"product_id": "PNT-005", "name": "Maple Syrup", "category": ItemCategory.PANTRY_BASICS, "current_price": 9.00, "previous_price": 6.50, "current_wholesale_price": 4.50, "previous_wholesale_price": 6.00, "retail_price_updated": "2025-04-15", "wholesale_price_updated": "2025-02-28"},
        {"product_id": "PNT-006", "name": "Balsamic Vinegar", "category": ItemCategory.PANTRY_BASICS, "current_price": 7.50, "previous_price": 5.25, "current_wholesale_price": 3.60, "previous_wholesale_price": 5.10, "retail_price_updated": "2025-06-01", "wholesale_price_updated": "2025-04-10"},
        {"product_id": "PNT-007", "name": "Herbal Tea Sampler", "category": ItemCategory.PANTRY_BASICS, "current_price": 6.50, "previous_price": 4.00, "current_wholesale_price": 3.10, "previous_wholesale_price": 4.50, "retail_price_updated": "2025-03-25", "wholesale_price_updated": "2025-02-10"},
        # Local Coffee - current $10-14, previous ~$5 lower
        {"product_id": "COF-001", "name": "House Blend Whole Bean", "category": ItemCategory.LOCAL_COFFEE, "current_price": 13.50, "previous_price": 8.50, "current_wholesale_price": 6.75, "previous_wholesale_price": 10.00, "retail_price_updated": "2025-05-01", "wholesale_price_updated": "2025-03-01"},
        {"product_id": "COF-002", "name": "Single Origin Ethiopian", "category": ItemCategory.LOCAL_COFFEE, "current_price": 14.00, "previous_price": 9.00, "current_wholesale_price": 7.00, "previous_wholesale_price": 11.50, "retail_price_updated": "2025-04-10", "wholesale_price_updated": "2025-02-15"},
        {"product_id": "COF-003", "name": "Cold Brew Concentrate", "category": ItemCategory.LOCAL_COFFEE, "current_price": 12.00, "previous_price": 7.25, "current_wholesale_price": 5.80, "previous_wholesale_price": 9.50, "retail_price_updated": "2025-06-01", "wholesale_price_updated": "2025-04-01"},
        {"product_id": "COF-004", "name": "Espresso Roast", "category": ItemCategory.LOCAL_COFFEE, "current_price": 13.00, "previous_price": 8.00, "current_wholesale_price": 6.50, "previous_wholesale_price": 10.25, "retail_price_updated": "2025-03-15", "wholesale_price_updated": "2025-01-20"},
        {"product_id": "COF-005", "name": "Decaf Blend", "category": ItemCategory.LOCAL_COFFEE, "current_price": 12.50, "previous_price": 7.50, "current_wholesale_price": 6.00, "previous_wholesale_price": 9.75, "retail_price_updated": "2025-05-15", "wholesale_price_updated": "2025-03-20"},
        {"product_id": "COF-006", "name": "Seasonal Roast", "category": ItemCategory.LOCAL_COFFEE, "current_price": 11.50, "previous_price": 6.75, "current_wholesale_price": 5.50, "previous_wholesale_price": 8.80, "retail_price_updated": "2025-02-20", "wholesale_price_updated": "2025-01-10"},
        # Personal Care - current $4-14, previous ~$2-5 lower
        {"product_id": "PRC-001", "name": "Lavender Lip Balm", "category": ItemCategory.PERSONAL_CARE, "current_price": 4.50, "previous_price": 2.75, "current_wholesale_price": 2.10, "previous_wholesale_price": 3.25, "retail_price_updated": "2025-04-01", "wholesale_price_updated": "2025-02-15"},
        {"product_id": "PRC-002", "name": "Shea Butter Hand Cream", "category": ItemCategory.PERSONAL_CARE, "current_price": 9.75, "previous_price": 6.50, "current_wholesale_price": 4.60, "previous_wholesale_price": 6.00, "retail_price_updated": "2025-03-10", "wholesale_price_updated": "2025-01-25"},
        {"product_id": "PRC-003", "name": "Rose Body Lotion", "category": ItemCategory.PERSONAL_CARE, "current_price": 12.00, "previous_price": 8.50, "current_wholesale_price": 5.80, "previous_wholesale_price": 7.50, "retail_price_updated": "2025-05-20", "wholesale_price_updated": "2025-03-15"},
        {"product_id": "PRC-004", "name": "Beeswax Candle", "category": ItemCategory.PERSONAL_CARE, "current_price": 14.00, "previous_price": 9.75, "current_wholesale_price": 6.70, "previous_wholesale_price": 8.25, "retail_price_updated": "2025-02-28", "wholesale_price_updated": "2025-01-10"},
        {"product_id": "PRC-005", "name": "Eucalyptus Bath Salts", "category": ItemCategory.PERSONAL_CARE, "current_price": 8.50, "previous_price": 5.50, "current_wholesale_price": 4.00, "previous_wholesale_price": 5.50, "retail_price_updated": "2025-06-01", "wholesale_price_updated": "2025-04-01"},
        {"product_id": "PRC-006", "name": "Coconut Oil Moisturizer", "category": ItemCategory.PERSONAL_CARE, "current_price": 11.00, "previous_price": 7.25, "current_wholesale_price": 5.20, "previous_wholesale_price": 6.75, "retail_price_updated": "2025-04-15", "wholesale_price_updated": "2025-02-20"},
        {"product_id": "PRC-007", "name": "Herbal Face Mist", "category": ItemCategory.PERSONAL_CARE, "current_price": 13.50, "previous_price": 9.00, "current_wholesale_price": 6.40, "previous_wholesale_price": 7.80, "retail_price_updated": "2025-03-25", "wholesale_price_updated": "2025-02-01"},
        # Stationery - current $5-9, previous same price
        {"product_id": "STN-001", "name": "Greeting Card Set", "category": ItemCategory.STATIONERY, "current_price": 7.50, "previous_price": 7.50, "current_wholesale_price": 3.50, "previous_wholesale_price": 4.75, "retail_price_updated": "2024-09-01", "wholesale_price_updated": "2025-01-15"},
        {"product_id": "STN-002", "name": "Kraft Notebooks (3-pack)", "category": ItemCategory.STATIONERY, "current_price": 8.00, "previous_price": 8.00, "current_wholesale_price": 3.80, "previous_wholesale_price": 5.00, "retail_price_updated": "2024-09-01", "wholesale_price_updated": "2025-02-01"},
        {"product_id": "STN-003", "name": "Washi Tape Collection", "category": ItemCategory.STATIONERY, "current_price": 6.50, "previous_price": 6.50, "current_wholesale_price": 3.00, "previous_wholesale_price": 4.25, "retail_price_updated": "2024-09-01", "wholesale_price_updated": "2025-03-10"},
        {"product_id": "STN-004", "name": "Fountain Pen Ink", "category": ItemCategory.STATIONERY, "current_price": 5.50, "previous_price": 5.50, "current_wholesale_price": 2.60, "previous_wholesale_price": 3.80, "retail_price_updated": "2024-09-01", "wholesale_price_updated": "2025-01-20"},
        {"product_id": "STN-005", "name": "Postcards (10-pack)", "category": ItemCategory.STATIONERY, "current_price": 9.00, "previous_price": 9.00, "current_wholesale_price": 4.20, "previous_wholesale_price": 5.50, "retail_price_updated": "2024-09-01", "wholesale_price_updated": "2025-02-15"},
        {"product_id": "STN-006", "name": "Calligraphy Pen Set", "category": ItemCategory.STATIONERY, "current_price": 8.50, "previous_price": 8.50, "current_wholesale_price": 4.00, "previous_wholesale_price": 5.25, "retail_price_updated": "2024-09-01", "wholesale_price_updated": "2025-03-01"},
        # Journals & Planners - current $12-22, previous ~$2 lower
        {"product_id": "JRN-001", "name": "Leather Bound Journal", "category": ItemCategory.JOURNALS_AND_PLANNERS, "current_price": 22.00, "previous_price": 20.00, "current_wholesale_price": 10.50, "previous_wholesale_price": 12.00, "retail_price_updated": "2025-04-01", "wholesale_price_updated": "2025-02-15"},
        {"product_id": "JRN-002", "name": "Weekly Planner", "category": ItemCategory.JOURNALS_AND_PLANNERS, "current_price": 18.50, "previous_price": 16.50, "current_wholesale_price": 8.80, "previous_wholesale_price": 10.25, "retail_price_updated": "2025-03-15", "wholesale_price_updated": "2025-01-20"},
        {"product_id": "JRN-003", "name": "Gratitude Journal", "category": ItemCategory.JOURNALS_AND_PLANNERS, "current_price": 15.00, "previous_price": 13.00, "current_wholesale_price": 7.10, "previous_wholesale_price": 8.50, "retail_price_updated": "2025-05-10", "wholesale_price_updated": "2025-03-01"},
        {"product_id": "JRN-004", "name": "Dot Grid Notebook", "category": ItemCategory.JOURNALS_AND_PLANNERS, "current_price": 14.00, "previous_price": 12.00, "current_wholesale_price": 6.60, "previous_wholesale_price": 8.00, "retail_price_updated": "2025-02-20", "wholesale_price_updated": "2025-01-05"},
        {"product_id": "JRN-005", "name": "Daily Planner", "category": ItemCategory.JOURNALS_AND_PLANNERS, "current_price": 20.00, "previous_price": 18.00, "current_wholesale_price": 9.50, "previous_wholesale_price": 11.00, "retail_price_updated": "2025-06-01", "wholesale_price_updated": "2025-04-10"},
        {"product_id": "JRN-006", "name": "Travel Journal", "category": ItemCategory.JOURNALS_AND_PLANNERS, "current_price": 16.50, "previous_price": 14.50, "current_wholesale_price": 7.80, "previous_wholesale_price": 9.25, "retail_price_updated": "2025-04-20", "wholesale_price_updated": "2025-02-28"},
        # Decor & Gifts - current $12-35, previous ~$2-5 lower
        {"product_id": "DCR-001", "name": "Scented Soy Candle", "category": ItemCategory.DECOR_AND_GIFTS, "current_price": 18.00, "previous_price": 14.50, "current_wholesale_price": 8.50, "previous_wholesale_price": 12.00, "retail_price_updated": "2025-05-01", "wholesale_price_updated": "2025-03-01"},
        {"product_id": "DCR-002", "name": "Ceramic Vase", "category": ItemCategory.DECOR_AND_GIFTS, "current_price": 28.00, "previous_price": 24.00, "current_wholesale_price": 13.20, "previous_wholesale_price": 17.50, "retail_price_updated": "2025-03-20", "wholesale_price_updated": "2025-01-15"},
        {"product_id": "DCR-003", "name": "Woven Throw Blanket", "category": ItemCategory.DECOR_AND_GIFTS, "current_price": 35.00, "previous_price": 30.00, "current_wholesale_price": 16.50, "previous_wholesale_price": 20.75, "retail_price_updated": "2025-04-10", "wholesale_price_updated": "2025-02-20"},
        {"product_id": "DCR-004", "name": "Framed Art Print", "category": ItemCategory.DECOR_AND_GIFTS, "current_price": 25.00, "previous_price": 21.50, "current_wholesale_price": 11.80, "previous_wholesale_price": 15.00, "retail_price_updated": "2025-06-01", "wholesale_price_updated": "2025-04-01"},
        {"product_id": "DCR-005", "name": "Decorative Tray", "category": ItemCategory.DECOR_AND_GIFTS, "current_price": 22.00, "previous_price": 18.00, "current_wholesale_price": 10.40, "previous_wholesale_price": 14.25, "retail_price_updated": "2025-02-15", "wholesale_price_updated": "2025-01-05"},
        {"product_id": "DCR-006", "name": "Linen Tea Towel Set", "category": ItemCategory.DECOR_AND_GIFTS, "current_price": 15.00, "previous_price": 12.50, "current_wholesale_price": 7.10, "previous_wholesale_price": 10.50, "retail_price_updated": "2025-05-15", "wholesale_price_updated": "2025-03-10"},
        {"product_id": "DCR-007", "name": "Macrame Plant Hanger", "category": ItemCategory.DECOR_AND_GIFTS, "current_price": 30.00, "previous_price": 26.00, "current_wholesale_price": 14.20, "previous_wholesale_price": 18.50, "retail_price_updated": "2025-03-30", "wholesale_price_updated": "2025-02-01"},
        # Seasonal Finds - current $18-50, previous ~$3-10 lower
        {"product_id": "SEA-001", "name": "Holiday Gift Bundle", "category": ItemCategory.SEASONAL_FINDS, "current_price": 45.00, "previous_price": 35.00, "current_wholesale_price": 21.50, "previous_wholesale_price": 29.00, "retail_price_updated": "2025-04-01", "wholesale_price_updated": "2025-02-01"},
        {"product_id": "SEA-002", "name": "Seasonal Candle Collection", "category": ItemCategory.SEASONAL_FINDS, "current_price": 38.00, "previous_price": 30.00, "current_wholesale_price": 18.00, "previous_wholesale_price": 25.50, "retail_price_updated": "2025-05-10", "wholesale_price_updated": "2025-03-15"},
        {"product_id": "SEA-003", "name": "Curated Gift Box", "category": ItemCategory.SEASONAL_FINDS, "current_price": 50.00, "previous_price": 40.00, "current_wholesale_price": 24.00, "previous_wholesale_price": 32.00, "retail_price_updated": "2025-03-01", "wholesale_price_updated": "2025-01-10"},
        {"product_id": "SEA-004", "name": "Seasonal Wreath", "category": ItemCategory.SEASONAL_FINDS, "current_price": 35.00, "previous_price": 28.00, "current_wholesale_price": 16.80, "previous_wholesale_price": 23.50, "retail_price_updated": "2025-06-01", "wholesale_price_updated": "2025-04-01"},
        {"product_id": "SEA-005", "name": "Limited Edition Print", "category": ItemCategory.SEASONAL_FINDS, "current_price": 28.00, "previous_price": 22.00, "current_wholesale_price": 13.50, "previous_wholesale_price": 19.75, "retail_price_updated": "2025-04-15", "wholesale_price_updated": "2025-02-20"},
        {"product_id": "SEA-006", "name": "Festive Table Runner", "category": ItemCategory.SEASONAL_FINDS, "current_price": 22.00, "previous_price": 18.00, "current_wholesale_price": 10.50, "previous_wholesale_price": 16.00, "retail_price_updated": "2025-05-20", "wholesale_price_updated": "2025-03-25"},
    ]

    item_catalog_df = pd.DataFrame(ITEM_CATALOG)
    item_catalog_df["category"] = item_catalog_df["category"].apply(lambda x: x.value)
    item_catalog_df
    return (ITEM_CATALOG,)


@app.cell
def _(ItemCategory, np):
    # Year-varying sale frequency weights by category.
    # Each category has a base weight per year-range, and individual products get
    # small per-item jitter around the base to create realistic variation.
    #
    # Year ranges: 2015-2019, 2020, 2021-2025
    # Weight scale: 0.0 (never sold) to 1.0 (highest frequency)
    #
    # Coffee: low early on (niche), highest after 2020 (became staple)
    # Personal Care / Stationery / Journals / Decor: high early (core boutique appeal),
    #   dip in 2020, moderate after
    # Snacks / Pantry / Seasonal: stable moderate, slightly higher post-2020

    CATEGORY_FREQUENCY_WEIGHTS = {
        ItemCategory.LOCAL_COFFEE: {
            "2015-2019": 0.30,
            "2020": 0.55,
            "2021-2025": 0.95,
        },
        ItemCategory.SNACKS_AND_TREATS: {
            "2015-2019": 0.50,
            "2020": 0.50,
            "2021-2025": 0.70,
        },
        ItemCategory.PANTRY_BASICS: {
            "2015-2019": 0.50,
            "2020": 0.50,
            "2021-2025": 0.70,
        },
        ItemCategory.SEASONAL_FINDS: {
            "2015-2019": 0.50,
            "2020": 0.50,
            "2021-2025": 0.70,
        },
        ItemCategory.PERSONAL_CARE: {
            "2015-2019": 0.80,
            "2020": 0.55,
            "2021-2025": 0.55,
        },
        ItemCategory.STATIONERY: {
            "2015-2019": 0.80,
            "2020": 0.55,
            "2021-2025": 0.55,
        },
        ItemCategory.JOURNALS_AND_PLANNERS: {
            "2015-2019": 0.80,
            "2020": 0.55,
            "2021-2025": 0.55,
        },
        ItemCategory.DECOR_AND_GIFTS: {
            "2015-2019": 0.80,
            "2020": 0.55,
            "2021-2025": 0.55,
        },
    }

    def get_year_period(year: int) -> str:
        """Map a year to its frequency weight period."""
        if year <= 2019:
            return "2015-2019"
        elif year == 2020:
            return "2020"
        else:
            return "2021-2025"

    def get_product_frequency_weight(product_id: str, category: ItemCategory, year: int, rng: np.random.Generator) -> float:
        """Get the sale frequency weight for a product in a given year.

        Applies per-item jitter around the category base weight so that
        individual products within a category have slightly different frequencies.
        """
        period = get_year_period(year)
        base_weight = CATEGORY_FREQUENCY_WEIGHTS[category][period]
        jitter = float(rng.uniform(-0.08, 0.08))
        return round(max(0.05, min(1.0, base_weight + jitter)), 3)

    def get_product_weights_for_year(catalog: list[dict], year: int, rng: np.random.Generator) -> np.ndarray:
        """Return normalized probability weights for all catalog items for a given year."""
        weights = np.array([
            get_product_frequency_weight(item["product_id"], item["category"], year, rng)
            for item in catalog
        ])
        return weights / weights.sum()

    return (
        CATEGORY_FREQUENCY_WEIGHTS,
        get_product_frequency_weight,
        get_product_weights_for_year,
        get_year_period,
    )


@app.cell
def _(BaseModel, Field, Optional, date, field_validator):
    class Customer(BaseModel):
        """A customer of the boutique gift shop."""

        customer_id: str = Field(description="Unique customer identifier (e.g., CUST-0001)")
        first_name: str = Field(description="Customer first name")
        last_name: str = Field(description="Customer last name")
        is_online_customer: bool = Field(description="True if customer shops online")
        is_instore_customer: bool = Field(description="True if customer shops in-store")
        loyalty_member: bool = Field(default=False, description="Whether the customer is enrolled in the loyalty program")

        # Optional fields - data not always available
        # signup_date and date_of_birth are only available for online customers or loyalty members
        signup_date: Optional[date] = Field(default=None, description="Date the customer first registered (online or loyalty signup)")
        date_of_birth: Optional[date] = Field(default=None, description="Customer date of birth")
        is_repeat_customer: Optional[bool] = Field(default=None, description="Whether this customer has made more than one purchase")
        phone_number: Optional[str] = Field(default=None, description="Customer phone number")
        email_address: Optional[str] = Field(default=None, description="Customer email address")
        zip_code: Optional[str] = Field(default=None, description="Customer zip code for geographic analysis")

        @field_validator("customer_id")
        @classmethod
        def validate_customer_id(cls, v: str) -> str:
            if not v.startswith("CUST-"):
                raise ValueError("customer_id must start with 'CUST-'")
            return v

    return (Customer,)


@app.cell
def _(BaseModel, Field, Optional, PaymentMethod, date, field_validator, time):
    class TransactionHeader(BaseModel):
        """Header-level transaction data (one row per transaction)."""

        transaction_header_id: str = Field(description="Unique transaction identifier (e.g., TXN-000001)")
        customer_id: str = Field(description="Reference to the customer who made this purchase")
        transaction_date: date = Field(description="Date of the transaction")
        transaction_time: time = Field(description="Time of the transaction")
        is_online: bool = Field(description="True if online purchase, False if in-person")
        payment_method: PaymentMethod = Field(description="How the customer paid")
        total_items: int = Field(ge=1, description="Total number of individual items purchased")
        subtotal: float = Field(ge=0, description="Sum of all line totals before tax")
        tax_rate: float = Field(default=0.07, description="Tax rate applied")
        tax: float = Field(ge=0, description="Tax amount")
        total: float = Field(ge=0, description="Final total (subtotal + tax)")

        # Optional fields - not always present
        promotion_code: Optional[str] = Field(default=None, description="Promotion code applied, if any")
        discount_amount: Optional[float] = Field(default=None, ge=0, description="Dollar amount discounted")
        discount_percentage: Optional[float] = Field(default=None, ge=0, le=100, description="Percentage discount applied")

        @field_validator("transaction_header_id")
        @classmethod
        def validate_transaction_header_id(cls, v: str) -> str:
            if not v.startswith("TXN-"):
                raise ValueError("transaction_header_id must start with 'TXN-'")
            return v

    class TransactionDetail(BaseModel):
        """Line-item detail for a transaction (one row per item per transaction).
        Only contains data from 2017-04-01 onward (new POS system)."""

        transaction_detail_id: str = Field(description="Unique line-item identifier (e.g., TXD-000001)")
        transaction_header_id: str = Field(description="Foreign key to TransactionHeader")
        product_id: str = Field(description="Foreign key to inventory product_id")
        quantity: int = Field(ge=1, description="Number of this item purchased")
        unit_price: float = Field(gt=0, description="Price per unit at time of sale")
        line_total: float = Field(gt=0, description="quantity * unit_price")

        @field_validator("transaction_detail_id")
        @classmethod
        def validate_transaction_detail_id(cls, v: str) -> str:
            if not v.startswith("TXD-"):
                raise ValueError("transaction_detail_id must start with 'TXD-'")
            return v

    class LegacyTransaction(BaseModel):
        """Flat transaction record from the old POS system (before 2017-04-01).
        One row per transaction with lists for multi-item purchases."""

        transaction_id: str = Field(description="Transaction identifier (e.g., TX-000001)")
        customer_id: str = Field(description="Reference to customer")
        transaction_date: date = Field(description="Date of the transaction")
        transaction_time: time = Field(description="Time of the transaction")
        payment_method: PaymentMethod = Field(description="How the customer paid")
        product_id: list[str] = Field(description="List of product IDs purchased")
        product_name: list[str] = Field(description="List of product names purchased")
        quantity: list[int] = Field(description="List of quantities for each product")
        unit_price: list[float] = Field(description="List of unit prices for each product")
        line_total: float = Field(gt=0, description="Total before tax (sum of qty * price for all items, after discount)")
        tax: float = Field(ge=0, description="Tax on the transaction")
        total_with_tax: float = Field(ge=0, description="Transaction total including tax")
        promotion_code: Optional[str] = Field(default=None, description="Promotion code if applied")
        discount_percentage: Optional[float] = Field(default=None, ge=0, le=100, description="Discount percentage if applied")

        @field_validator("transaction_id")
        @classmethod
        def validate_transaction_id(cls, v: str) -> str:
            if not v.startswith("TX-"):
                raise ValueError("transaction_id must start with 'TX-'")
            return v

    return LegacyTransaction, TransactionDetail, TransactionHeader


@app.cell
def _(BaseModel, Field, ItemCategory, date, field_validator):
    class InventoryItem(BaseModel):
        """An item in the store's inventory."""

        product_id: str = Field(description="Unique product identifier (e.g., SNK-001)")
        name: str = Field(description="Display name of the item")
        category: ItemCategory = Field(description="Product category")
        current_retail_price: float = Field(gt=0, description="Current retail price")
        previous_retail_price: float = Field(gt=0, description="Previous retail price")
        current_wholesale_price: float = Field(gt=0, description="Current wholesale cost")
        previous_wholesale_price: float = Field(gt=0, description="Previous wholesale cost")
        retail_price_updated: date = Field(description="Date the retail price was last updated")
        wholesale_price_updated: date = Field(description="Date the wholesale price was last updated")
        current_quantity: int = Field(ge=0, description="Number of units currently in stock")
        reorder_point: int = Field(ge=0, description="Quantity at which to reorder")
        supplier: str = Field(description="Name of the supplier")
        last_restocked: date = Field(description="Date the item was last restocked")
        is_active: bool = Field(default=True, description="Whether the item is currently being sold")

        @field_validator("product_id")
        @classmethod
        def validate_product_id(cls, v: str) -> str:
            valid_prefixes = ("SNK", "PNT", "COF", "PRC", "STN", "JRN", "DCR", "SEA")
            if not any(v.startswith(p) for p in valid_prefixes):
                raise ValueError(f"product_id must start with one of {valid_prefixes}")
            return v

    return


@app.cell
def _(BaseModel, Field, ItemCategory, Optional, date, field_validator):
    class ProductDescription(BaseModel):
        """Product description dimension (Type 2 SCD) - tracks product identity over time."""

        product_description_id: str = Field(description="Surrogate key (e.g., PD-000001)")
        product_id: str = Field(description="Natural key linking to product catalog")
        name: str = Field(description="Product display name")
        category: ItemCategory = Field(description="Product category")
        sale_frequency_weight: float = Field(ge=0, le=1.0, description="Relative sale frequency weight for this product (0.0-1.0)")
        effective_date: date = Field(description="Date this record became active")
        expiration_date: Optional[date] = Field(default=None, description="Date this record was superseded (None if current)")
        is_current: bool = Field(default=True, description="Whether this is the active record")

        @field_validator("product_description_id")
        @classmethod
        def validate_id(cls, v: str) -> str:
            if not v.startswith("PD-"):
                raise ValueError("product_description_id must start with 'PD-'")
            return v

    class ProductPrice(BaseModel):
        """Product price dimension (Type 2 SCD) - snapshot of pricing at a point in time."""

        product_price_id: str = Field(description="Surrogate key (e.g., PP-000001)")
        product_id: str = Field(description="Natural key linking to product catalog")
        retail_price: float = Field(gt=0, description="Retail price during this period")
        wholesale_price: float = Field(gt=0, description="Wholesale cost during this period")
        effective_date: date = Field(description="Date this price became active")
        expiration_date: Optional[date] = Field(default=None, description="Date this price was superseded (None if current)")
        is_current: bool = Field(default=True, description="Whether this is the active price record")

        @field_validator("product_price_id")
        @classmethod
        def validate_id(cls, v: str) -> str:
            if not v.startswith("PP-"):
                raise ValueError("product_price_id must start with 'PP-'")
            return v

    return ProductDescription, ProductPrice


@app.cell
def _(AgeDemographic, BaseModel, Field, Optional, date, field_validator):
    class EmailCampaign(BaseModel):
        """An email marketing campaign sent to customers."""

        campaign_id: str = Field(description="Unique campaign identifier (e.g., CAMP-001)")
        campaign_name: str = Field(description="Internal name for the campaign")
        target_age_demographic: AgeDemographic = Field(description="Age group this campaign targets")
        promotion_code: str = Field(description="Promo code included in the email")
        subject_line: str = Field(description="Email subject line")
        email_text: str = Field(description="Body text of the email")
        click_through_rate: float = Field(ge=0, le=1, description="Proportion of recipients who clicked a link")
        open_rate: float = Field(ge=0, le=1, description="Proportion of recipients who opened the email")
        customers_reached: int = Field(ge=0, description="Number of customers the email was sent to")
        start_date: date = Field(description="Campaign start date")
        end_date: date = Field(description="Campaign end date")
        conversion_rate: Optional[float] = Field(default=None, ge=0, le=1, description="Proportion who made a purchase from this campaign")
        revenue_generated: Optional[float] = Field(default=None, ge=0, description="Total revenue attributed to this campaign")

        @field_validator("campaign_id")
        @classmethod
        def validate_campaign_id(cls, v: str) -> str:
            if not v.startswith("CAMP-"):
                raise ValueError("campaign_id must start with 'CAMP-'")
            return v

    return (EmailCampaign,)


@app.cell
def _(mo):
    mo.md("""
    ## Data Generation Configuration

    Use the controls below to set how much synthetic data to generate.
    """)
    return


@app.cell
def _(mo):
    num_customers_slider = mo.ui.slider(
        start=50, stop=1000, step=50, value=200, label="Number of Customers"
    )
    num_transactions_slider = mo.ui.slider(
        start=500, stop=10000, step=500, value=3000, label="Number of Transactions (2015-2025)"
    )
    mo.vstack([num_customers_slider, num_transactions_slider])
    return num_customers_slider, num_transactions_slider


@app.cell
def _(
    AgeDemographic,
    Customer,
    EmailCampaign,
    GaussianMixture,
    ITEM_CATALOG,
    LegacyTransaction,
    PaymentMethod,
    ProductDescription,
    ProductPrice,
    TransactionDetail,
    TransactionHeader,
    date,
    fake,
    get_product_frequency_weight,
    get_product_weights_for_year,
    get_year_period,
    np,
    time,
    timedelta,
):
    def generate_customers(n: int) -> list[Customer]:
        """Generate n synthetic customer records.

        Customer channel rules:
        - At least 25% are both online AND in-store
        - Remaining split between online-only and in-store-only

        Birthday/signup date rules:
        - Online customers always have signup_date; birthday available ~70% of the time
        - In-store-only (not loyalty): no birthday, no signup_date
        - In-store-only + loyalty member: include birthday and signup_date
        """
        customers = []
        n_both = max(1, int(n * 0.25))
        n_remaining = n - n_both

        channel_assignments = (
            [("both", True, True)] * n_both
            + [("online", True, False)] * int(n_remaining * 0.45)
            + [("instore", False, True)] * (n_remaining - int(n_remaining * 0.45))
        )
        np.random.shuffle(channel_assignments)

        for i in range(1, n + 1):
            _, is_online, is_instore = channel_assignments[i - 1]
            loyalty = fake.boolean(chance_of_getting_true=40)

            has_phone = False
            has_email = False
            has_zip = False

            # Determine signup_date and date_of_birth based on channel + loyalty
            if is_online:
                signup = fake.date_between(start_date="-3y", end_date="today")
                dob = fake.date_of_birth(minimum_age=18, maximum_age=75) if fake.boolean(chance_of_getting_true=70) else None
                has_phone = True
                has_email = True
                has_zip = True
            elif loyalty:
                signup = fake.date_between(start_date="-3y", end_date="today")
                dob = fake.date_of_birth(minimum_age=18, maximum_age=75)
                has_phone = True
                has_email = True
                has_zip = True
            else:
                signup = None
                dob = None

            customer = Customer(
                customer_id=f"CUST-{i:04d}",
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                is_online_customer=is_online,
                is_instore_customer=is_instore,
                loyalty_member=loyalty,
                signup_date=signup,
                date_of_birth=dob,
                is_repeat_customer=fake.boolean(chance_of_getting_true=55) if fake.boolean(chance_of_getting_true=80) else None,
                phone_number=fake.phone_number() if has_phone else None,
                email_address=fake.email() if has_email else None,
                zip_code=fake.zipcode() if has_zip else None,
            )
            customers.append(customer)
        return customers

    # def generate_inventory() -> list[InventoryItem]:
    #     """Generate inventory records from the item catalog."""
    #     suppliers = [
    #         "Mountain Valley Co-op", "Coastal Artisans LLC", "Heritage Goods Supply",
    #         "Sunrise Distributors", "Green Path Trading", "Handcraft Collective",
    #         "Local Roots Supply", "Evergreen Imports",
    #     ]
    #     inventory = []
    #     for item in ITEM_CATALOG:
    #         inv_item = InventoryItem(
    #             product_id=item["product_id"],
    #             name=item["name"],
    #             category=item["category"],
    #             current_retail_price=item["current_price"],
    #             previous_retail_price=item["previous_price"],
    #             current_wholesale_price=item["current_wholesale_price"],
    #             previous_wholesale_price=item["previous_wholesale_price"],
    #             retail_price_updated=item["retail_price_updated"],
    #             wholesale_price_updated=item["wholesale_price_updated"],
    #             current_quantity=int(np.random.randint(5, 120)),
    #             reorder_point=int(np.random.randint(5, 25)),
    #             supplier=fake.random_element(suppliers),
    #             last_restocked=fake.date_between(start_date="-60d", end_date="today"),
    #             is_active=fake.boolean(chance_of_getting_true=95),
    #         )
    #         inventory.append(inv_item)
    #     return inventory

    def _build_time_gmm(is_weekend: bool) -> GaussianMixture:
        """Build a fitted GaussianMixture model for transaction hours.

        Uses sklearn's GaussianMixture with manually set parameters to define
        realistic shopping time distributions.

        Weekday peaks: 11-12pm (lunch), 5-7pm (after work)
        Weekend peaks: 10am-2pm (morning shopping), 3-6pm (afternoon browse)
        """
        gmm = GaussianMixture(n_components=4 if not is_weekend else 3, random_state=42)

        if is_weekend:
            gmm.means_ = np.array([[12.0], [16.5], [9.5]])
            gmm.covariances_ = np.array([[[1.44]], [[1.0]], [[0.64]]])
            gmm.weights_ = np.array([0.55, 0.35, 0.10])
            gmm.precisions_cholesky_ = np.linalg.cholesky(
                np.linalg.inv(gmm.covariances_)
            )
        else:
            gmm.means_ = np.array([[11.5], [18.0], [14.0], [9.0]])
            gmm.covariances_ = np.array([[[0.49]], [[1.0]], [[2.25]], [[0.36]]])
            gmm.weights_ = np.array([0.35, 0.40, 0.15, 0.10])
            gmm.precisions_cholesky_ = np.linalg.cholesky(
                np.linalg.inv(gmm.covariances_)
            )

        gmm.converged_ = True
        gmm.n_iter_ = 0
        return gmm

    weekday_gmm = _build_time_gmm(is_weekend=False)
    weekend_gmm = _build_time_gmm(is_weekend=True)

    def _sample_transaction_hours(n: int, is_weekend: bool, rng: np.random.Generator) -> np.ndarray:
        """Sample n transaction hours from the appropriate GMM with jitter."""
        gmm = weekend_gmm if is_weekend else weekday_gmm
        samples, _ = gmm.sample(n)
        jitter = rng.uniform(-0.33, 0.33, size=(n, 1))
        samples = samples + jitter
        return np.clip(samples.flatten(), 8.0, 20.99)

    def _fractional_hour_to_time(hour_float: float) -> time:
        """Convert a fractional hour (e.g. 14.75) to a time object."""
        h = int(hour_float)
        remainder = (hour_float - h) * 60
        m = int(remainder)
        s = int((remainder - m) * 60)
        return time(hour=min(h, 20), minute=min(m, 59), second=min(s, 59))

    def _build_date_gmm() -> GaussianMixture:
        """Build a GMM for monthly transaction distribution within a year.

        Models seasonal retail pattern:
        - Jan/Feb: low volume (post-holiday lull)
        - Mid-March to April: spring pickup
        - May-August: high volume, peak in late July/early August
        - September: slight slump (back-to-routine)
        - Oct/Nov/Dec: holiday spending surge
        """
        gmm = GaussianMixture(n_components=5, random_state=42)
        gmm.means_ = np.array([[7.5], [11.0], [3.5], [5.5], [1.5]])
        gmm.covariances_ = np.array([[[1.44]], [[0.64]], [[0.49]], [[0.64]], [[0.36]]])
        gmm.weights_ = np.array([0.35, 0.30, 0.15, 0.12, 0.08])
        gmm.precisions_cholesky_ = np.linalg.cholesky(
            np.linalg.inv(gmm.covariances_)
        )
        gmm.converged_ = True
        gmm.n_iter_ = 0
        return gmm

    date_gmm = _build_date_gmm()

    def _sample_transaction_dates(n: int, rng: np.random.Generator) -> list[date]:
        """Sample transaction dates across 2020-2025 using the seasonal GMM.

        2020-2021 have significantly fewer transactions (~40% of normal).
        2022-2025 have full volume. The seasonal pattern is consistent across all years.
        """
        year_weights = np.array([0.3, 0.35, 0.12, 0.14, 0.18, 0.08, 0.10, 0.18, 0.20, 0.22, 0.22])
        year_weights = year_weights / year_weights.sum()
        years = np.array([2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025])

        sampled_years = rng.choice(years, size=n, p=year_weights)

        month_samples, _ = date_gmm.sample(n)
        jitter = rng.uniform(-0.5, 0.5, size=(n, 1))
        month_samples = month_samples + jitter
        month_samples = np.clip(month_samples.flatten(), 1.0, 12.99)

        store_opening = date(2015, 3, 7)
        dates = []
        for i in range(n):
            year = int(sampled_years[i])
            month_float = month_samples[i]
            month = int(month_float)
            day_fraction = month_float - month
            if month in (1, 3, 5, 7, 8, 10, 12):
                max_day = 31
            elif month in (4, 6, 9, 11):
                max_day = 30
            else:
                max_day = 29 if year % 4 == 0 else 28
            day = max(1, min(int(day_fraction * max_day) + 1, max_day))
            # Cap at Dec 31, 2025
            if year == 2025 and month > 12:
                month = 12
                day = min(day, 31)
            dates.append(date(year, month, day))

        # Redistribute any dates before store opening to after it within same year
        for idx, d in enumerate(dates):
            if d < store_opening:
                days_available = (date(2015, 12, 31) - store_opening).days
                offset = int(rng.integers(0, days_available + 1))
                dates[idx] = store_opening + timedelta(days=offset)

        return dates

    POS_CUTOVER_DATE = date(2017, 4, 1)

    def generate_transactions(n: int, customer_ids: list[str]) -> tuple[list[TransactionHeader], list[TransactionDetail], list[LegacyTransaction]]:
        """Generate n synthetic transactions.

        Transactions before 2017-04-01 go into the legacy flat table (old POS system).
        Transactions on or after 2017-04-01 use the new POS format (header + detail tables).
        """
        tax_rate = 0.07
        promo_codes = ["WELCOME10", "SPRING15", "LOYALTY20", "GIFT5", "SEASONAL25", "FRIENDS10"]
        headers = []
        details = []
        legacy_transactions = []
        detail_counter = 0
        legacy_counter = 0
        header_counter = 0
        rng = np.random.default_rng(42)

        txn_dates = _sample_transaction_dates(n, rng)
        txn_dates.sort()
        weekend_mask = np.array([d.weekday() >= 5 for d in txn_dates])
        n_weekend = int(weekend_mask.sum())
        n_weekday = n - n_weekend

        weekday_hours = _sample_transaction_hours(max(n_weekday, 1), False, rng)
        weekend_hours = _sample_transaction_hours(max(n_weekend, 1), True, rng)
        weekday_idx, weekend_idx = 0, 0

        rng_weights = np.random.default_rng(99)
        weight_cache = {}
        catalog_indices = np.arange(len(ITEM_CATALOG))

        for i in range(1, n + 1):
            cust_id = fake.random_element(customer_ids)
            is_online = fake.boolean(chance_of_getting_true=35)
            txn_date = txn_dates[i - 1]
            is_weekend = weekend_mask[i - 1]

            if is_weekend:
                hour_float = float(weekend_hours[weekend_idx % len(weekend_hours)])
                weekend_idx += 1
            else:
                hour_float = float(weekday_hours[weekday_idx % len(weekday_hours)])
                weekday_idx += 1

            txn_time = _fractional_hour_to_time(hour_float)

            num_line_items = int(np.random.choice([1, 2, 3, 4, 5], p=[0.30, 0.35, 0.20, 0.10, 0.05]))

            txn_year = txn_date.year
            period_key = get_year_period(txn_year)
            if period_key not in weight_cache:
                weight_cache[period_key] = get_product_weights_for_year(ITEM_CATALOG, txn_year, rng_weights)
            weights = weight_cache[period_key]

            chosen_indices = rng.choice(
                catalog_indices, size=min(num_line_items, len(ITEM_CATALOG)),
                replace=False, p=weights
            )
            selected_items = [ITEM_CATALOG[idx] for idx in chosen_indices]

            has_promo = fake.boolean(chance_of_getting_true=15)
            promo_code = fake.random_element(promo_codes) if has_promo else None
            discount_pct = None
            if has_promo:
                discount_pct = float(fake.random_element([5, 10, 15, 20, 25]))

            if is_online:
                payment = fake.random_element([PaymentMethod.CREDIT_CARD, PaymentMethod.DEBIT_CARD, PaymentMethod.MOBILE_PAY])
            else:
                payment = fake.random_element(list(PaymentMethod))

            if txn_date < POS_CUTOVER_DATE:
                # Legacy POS: one row per transaction with lists for items
                legacy_counter += 1
                product_ids = []
                product_names = []
                quantities = []
                unit_prices = []
                subtotal = 0.0

                for catalog_item in selected_items:
                    qty = int(np.random.choice([1, 2, 3], p=[0.70, 0.25, 0.05]))
                    product_ids.append(catalog_item["product_id"])
                    product_names.append(catalog_item["name"])
                    quantities.append(qty)
                    unit_prices.append(catalog_item["current_price"])
                    subtotal += catalog_item["current_price"] * qty

                subtotal = round(subtotal, 2)
                if discount_pct:
                    subtotal = round(subtotal * (1 - discount_pct / 100), 2)
                txn_tax = round(subtotal * tax_rate, 2)
                txn_total = round(subtotal + txn_tax, 2)

                legacy_txn = LegacyTransaction(
                    transaction_id=f"TX-{legacy_counter:06d}",
                    customer_id=cust_id,
                    transaction_date=txn_date,
                    transaction_time=txn_time,
                    payment_method=payment,
                    product_id=product_ids,
                    product_name=product_names,
                    quantity=quantities,
                    unit_price=unit_prices,
                    line_total=subtotal,
                    tax=txn_tax,
                    total_with_tax=txn_total,
                    promotion_code=promo_code,
                    discount_percentage=discount_pct,
                )
                legacy_transactions.append(legacy_txn)
            else:
                # New POS: header + detail tables
                header_counter += 1
                header_id = f"TXN-{header_counter:06d}"

                total_qty = 0
                line_totals = []
                for catalog_item in selected_items:
                    detail_counter += 1
                    qty = int(np.random.choice([1, 2, 3], p=[0.70, 0.25, 0.05]))
                    line_total = round(catalog_item["current_price"] * qty, 2)
                    line_totals.append(line_total)
                    total_qty += qty

                    detail = TransactionDetail(
                        transaction_detail_id=f"TXD-{detail_counter:06d}",
                        transaction_header_id=header_id,
                        product_id=catalog_item["product_id"],
                        quantity=qty,
                        unit_price=catalog_item["current_price"],
                        line_total=line_total,
                    )
                    details.append(detail)

                subtotal = round(sum(line_totals), 2)
                discount_amt = None
                if has_promo and discount_pct:
                    discount_amt = round(subtotal * (discount_pct / 100), 2)
                    subtotal = round(subtotal - discount_amt, 2)

                tax = round(subtotal * tax_rate, 2)
                total = round(subtotal + tax, 2)

                header = TransactionHeader(
                    transaction_header_id=header_id,
                    customer_id=cust_id,
                    transaction_date=txn_date,
                    transaction_time=txn_time,
                    is_online=is_online,
                    payment_method=payment,
                    total_items=total_qty,
                    subtotal=subtotal,
                    tax_rate=tax_rate,
                    tax=tax,
                    total=total,
                    promotion_code=promo_code,
                    discount_amount=discount_amt,
                    discount_percentage=discount_pct,
                )
                headers.append(header)
        return headers, details, legacy_transactions

    def _thanksgiving_date(year: int) -> date:
        """Return the date of Thanksgiving (4th Thursday of November) for a given year."""
        # Find first Thursday of November
        nov1 = date(year, 11, 1)
        # weekday(): 0=Monday, 3=Thursday
        first_thursday = nov1 + timedelta(days=(3 - nov1.weekday()) % 7)
        # 4th Thursday
        return first_thursday + timedelta(weeks=3)

    def generate_email_campaigns(total_customers: int) -> list[EmailCampaign]:
        """Generate structured email campaigns from 2015-2025.

        Fixed annual campaigns:
        - Memorial Day Sale (10 days in May)
        - July 4th Sale (12 days in June/July)
        - Black Friday Sale (1 day, day after Thanksgiving)
        - Holiday Sale (12 days ending Dec 23)

        Special campaigns:
        - Store Opening Sale (2015, 50% off, 5 days)
        - Anniversary Sale (2020 and 2025, 10% off, 5 days)

        Plus 2-3 random seasonal promotions per year.
        """
        campaigns = []
        rng_camp = np.random.default_rng(99)
        campaign_idx = 1

        discount_options = [10, 15, 20, 25, 30]

        random_promo_pool = [
            ("Winter Clearance", "New year, new deals - save on winter favorites!", "WINTER", [1], 5),
            ("Valentine's Day Sale", "Share the love with gifts they'll adore", "VDAY", [2], 5),
            ("Spring Fling Sale", "Fresh picks for the new season", "SPRING", [3], 7),
            ("Easter Weekend Sale", "Hop into savings this Easter weekend", "EASTER", [4], 4),
            ("Mother's Day Special", "Show her how much she means to you", "MOM", [5], 5),
            ("Father's Day Deals", "Gifts he'll actually love", "DAD", [6], 5),
            ("Back to School Sale", "Stock up on stationery and planners", "BTS", [8], 7),
            ("Labor Day Sale", "End-of-summer savings event", "LABOR", [9], 4),
            ("Fall Refresh Sale", "Cozy up with autumn favorites", "FALL", [10], 5),
            ("Customer Appreciation Day", "Thank you! Enjoy a special discount", "THANKS", [3, 6, 9], 3),
            ("Flash Sale", "24 hours only - don't miss out!", "FLASH", [2, 4, 7, 10], 1),
            ("Stationery Week", "Stock up on cards, notebooks, and more", "STATIONERY", [1, 3, 8], 7),
        ]

        def _make_campaign_record(idx, name, subject, promo_code, start_dt, end_dt, discount_pct):
            open_rate = round(float(rng_camp.uniform(0.18, 0.50)), 3)
            ctr = round(float(rng_camp.uniform(0.03, open_rate * 0.55)), 3)
            reached = int(rng_camp.integers(int(total_customers * 0.3), max(total_customers, int(total_customers * 0.3) + 1)))
            conversion = round(float(rng_camp.uniform(0.01, max(0.02, ctr * 0.7))), 3)
            avg_order = float(rng_camp.uniform(18, 65))
            revenue = round(reached * conversion * avg_order, 2)

            email_body = (
                f"Hi {{{{first_name}}}},\n\n{subject}\n\n"
                f"Use code {promo_code} at checkout for {discount_pct}% off. "
                f"Shop now at our store or online!\n\n"
                f"Best,\nThe CapFinch Boutique Team"
            )

            return EmailCampaign(
                campaign_id=f"CAMP-{idx:03d}",
                campaign_name=name,
                target_age_demographic=fake.random_element(list(AgeDemographic)),
                promotion_code=promo_code,
                subject_line=subject,
                email_text=email_body,
                click_through_rate=ctr,
                open_rate=open_rate,
                customers_reached=reached,
                start_date=start_dt,
                end_date=end_dt,
                conversion_rate=conversion,
                revenue_generated=revenue,
            )

        for year in range(2015, 2026):
            year_seed = year - 2015

            # --- Store Opening Sale (2015 only) ---
            if year == 2015:
                start = date(2015, 3, 7)
                end = start + timedelta(days=4)
                campaigns.append(_make_campaign_record(
                    campaign_idx, "Grand Opening Sale",
                    "We're open! Celebrate with 50% off everything!",
                    "GRAND50", start, end, 50
                ))
                campaign_idx += 1

            # --- Anniversary Sales (2020, 2025) ---
            if year in (2020, 2025):
                start = date(year, 3, 2)
                end = start + timedelta(days=4)
                anniv_year = year - 2015
                campaigns.append(_make_campaign_record(
                    campaign_idx, f"{anniv_year}-Year Anniversary Sale",
                    f"Celebrating {anniv_year} years! Enjoy 10% off everything!",
                    f"ANNIV{anniv_year}", start, end, 10
                ))
                campaign_idx += 1

            # --- Campaign 1: Memorial Day Sale (10 days in May) ---
            mem_discount = discount_options[(year_seed * 3) % len(discount_options)]
            mem_start = date(year, 5, 18)
            mem_end = mem_start + timedelta(days=9)
            mem_code = f"MEMORIAL{mem_discount}{str(year)[2:]}"
            campaigns.append(_make_campaign_record(
                campaign_idx, "Memorial Day Sale",
                f"Memorial Day Sale - {mem_discount}% off sitewide!",
                mem_code, mem_start, mem_end, mem_discount
            ))
            campaign_idx += 1

            # --- Campaign 2: July 4th Sale (12 days in June/July) ---
            jul4_discount = discount_options[(year_seed * 7 + 1) % len(discount_options)]
            jul4_start = date(year, 6, 26)
            jul4_end = jul4_start + timedelta(days=11)
            jul4_code = f"JULY4TH{jul4_discount}{str(year)[2:]}"
            campaigns.append(_make_campaign_record(
                campaign_idx, "July 4th Sale",
                f"Celebrate Independence Day with {jul4_discount}% off!",
                jul4_code, jul4_start, jul4_end, jul4_discount
            ))
            campaign_idx += 1

            # --- Campaign 3: Black Friday Sale (1 day) ---
            bf_discount = discount_options[(year_seed * 11 + 2) % len(discount_options)]
            thanksgiving = _thanksgiving_date(year)
            bf_date = thanksgiving + timedelta(days=1)
            bf_code = f"BLKFRI{bf_discount}{str(year)[2:]}"
            campaigns.append(_make_campaign_record(
                campaign_idx, "Black Friday Sale",
                f"Black Friday Blowout - {bf_discount}% off everything, today only!",
                bf_code, bf_date, bf_date, bf_discount
            ))
            campaign_idx += 1

            # --- Campaign 4: Holiday Sale (12 days ending Dec 23) ---
            hol_discount = discount_options[(year_seed * 13 + 3) % len(discount_options)]
            hol_end = date(year, 12, 23)
            hol_start = hol_end - timedelta(days=11)
            hol_code = f"HOLIDAY{hol_discount}{str(year)[2:]}"
            campaigns.append(_make_campaign_record(
                campaign_idx, "Holiday Sale",
                f"Holiday Sale - {hol_discount}% off to finish your gift list!",
                hol_code, hol_start, hol_end, hol_discount
            ))
            campaign_idx += 1

            # --- 2-3 Random Promotions per year ---
            n_random = int(rng_camp.choice([2, 2, 3, 3, 3]))
            available_promos = list(range(len(random_promo_pool)))
            rng_camp.shuffle(available_promos)
            chosen_promos = available_promos[:n_random]

            for promo_idx in chosen_promos:
                promo_name, promo_subject, promo_prefix, month_options, duration = random_promo_pool[promo_idx]
                promo_discount = int(rng_camp.choice([10, 15, 20, 25]))
                month = int(rng_camp.choice(month_options))
                max_start_day = 28 - duration
                start_day = int(rng_camp.integers(1, max(2, max_start_day)))
                promo_start = date(year, month, start_day)
                promo_end = promo_start + timedelta(days=duration - 1)
                promo_code = f"{promo_prefix}{promo_discount}{str(year)[2:]}"

                campaigns.append(_make_campaign_record(
                    campaign_idx, promo_name, promo_subject,
                    promo_code, promo_start, promo_end, promo_discount
                ))
                campaign_idx += 1

        campaigns.sort(key=lambda c: c.start_date)
        return campaigns

    def generate_product_scd() -> tuple[list[ProductDescription], list[ProductPrice]]:
        """Generate Type 2 SCD snapshots for product descriptions and prices.

        Creates a price history from 2015-2025 where each product gets periodic
        price changes (roughly every 1-3 years). The current catalog's
        previous_price/current_price represent the most recent transition; earlier
        prices are interpolated backward.
        """
        rng_scd = np.random.default_rng(77)
        descriptions = []
        prices = []
        desc_counter = 0
        price_counter = 0

        for item in ITEM_CATALOG:
            product_id = item["product_id"]
            name = item["name"]
            category = item["category"]
            current_retail = item["current_price"]
            previous_retail = item["previous_price"]
            current_wholesale = item["current_wholesale_price"]
            previous_wholesale = item["previous_wholesale_price"]

            # Product description: single record per product (name hasn't changed)
            # sale_frequency_weight reflects the current period (2021-2025)
            desc_counter += 1
            current_weight = get_product_frequency_weight(product_id, category, 2025, rng_scd)
            descriptions.append(ProductDescription(
                product_description_id=f"PD-{desc_counter:06d}",
                product_id=product_id,
                name=name,
                category=category,
                sale_frequency_weight=current_weight,
                effective_date=date(2015, 3, 7),
                expiration_date=None,
                is_current=True,
            ))

            # Price history: generate 3-5 price snapshots from store opening to now
            n_snapshots = int(rng_scd.integers(3, 6))
            # Work backward from current price to generate a realistic price ladder
            # Prices generally increase over time with small random variation
            retail_prices = [current_retail, previous_retail]
            wholesale_prices = [current_wholesale, previous_wholesale]

            for i in range(n_snapshots - 2):
                # Earlier prices are lower, with some randomness
                factor = float(rng_scd.uniform(0.80, 0.95))
                retail_prices.append(round(retail_prices[-1] * factor, 2))
                wholesale_prices.append(round(wholesale_prices[-1] * factor, 2))

            # Reverse so oldest price is first
            retail_prices.reverse()
            wholesale_prices.reverse()

            # Generate effective dates spread across 2015-2025
            total_days = (date(2025, 6, 1) - date(2015, 3, 7)).days
            segment = total_days // n_snapshots
            effective_dates = []
            for i in range(n_snapshots):
                if i == 0:
                    effective_dates.append(date(2015, 3, 7))
                else:
                    base_day = segment * i
                    jitter = int(rng_scd.integers(-30, 31))
                    day_offset = max(1, base_day + jitter)
                    eff = date(2015, 3, 7) + timedelta(days=day_offset)
                    if eff <= effective_dates[-1]:
                        eff = effective_dates[-1] + timedelta(days=30)
                    effective_dates.append(eff)

            for i in range(n_snapshots):
                price_counter += 1
                is_last = i == n_snapshots - 1
                exp_date = effective_dates[i + 1] - timedelta(days=1) if not is_last else None

                prices.append(ProductPrice(
                    product_price_id=f"PP-{price_counter:06d}",
                    product_id=product_id,
                    retail_price=retail_prices[i],
                    wholesale_price=wholesale_prices[i],
                    effective_date=effective_dates[i],
                    expiration_date=exp_date,
                    is_current=is_last,
                ))

        return descriptions, prices

    return (
        generate_customers,
        generate_email_campaigns,
        generate_product_scd,
        generate_transactions,
    )


@app.cell
def _(
    generate_customers,
    generate_email_campaigns,
    generate_product_scd,
    generate_transactions,
    num_customers_slider,
    num_transactions_slider,
    pd,
):
    customers = generate_customers(num_customers_slider.value)
    # inventory = generate_inventory()
    customer_ids = [c.customer_id for c in customers]
    headers, details, legacy_transactions = generate_transactions(num_transactions_slider.value, customer_ids)
    campaigns = generate_email_campaigns(len(customers))
    product_descriptions, product_prices = generate_product_scd()

    customers_df = pd.DataFrame([c.model_dump() for c in customers])
    # inventory_df = pd.DataFrame([inv.model_dump() for inv in inventory])
    campaigns_df = pd.DataFrame([camp.model_dump() for camp in campaigns])
    product_descriptions_df = pd.DataFrame([d.model_dump() for d in product_descriptions])
    product_prices_df = pd.DataFrame([p.model_dump() for p in product_prices])

    transaction_headers_df = pd.DataFrame([h.model_dump() for h in headers])
    transaction_details_df = pd.DataFrame([d.model_dump() for d in details])
    legacy_transactions_df = pd.DataFrame([lt.model_dump() for lt in legacy_transactions])

    transaction_headers_df["transaction_hour"] = transaction_headers_df["transaction_time"].apply(
        lambda t: t.hour + t.minute / 60 if hasattr(t, "hour") else t.hour
    )
    txn_dt = pd.to_datetime(transaction_headers_df["transaction_date"])
    transaction_headers_df["day_of_week"] = txn_dt.dt.dayofweek
    transaction_headers_df["is_weekend"] = transaction_headers_df["day_of_week"] >= 5
    transaction_headers_df["year"] = txn_dt.dt.year
    transaction_headers_df["month"] = txn_dt.dt.month
    return (
        campaigns_df,
        customers_df,
        legacy_transactions_df,
        product_descriptions_df,
        product_prices_df,
        transaction_details_df,
        transaction_headers_df,
    )


@app.cell
def _(mo):
    mo.md("""
    ## Generated Data Preview
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    ### Customers
    """)
    return


@app.cell
def _(customers_df):
    customers_df.head(10)
    return


@app.cell
def _(mo):
    mo.md("""
    ### Transaction Headers (New POS — 2017-04-01 onward)
    """)
    return


@app.cell
def _(transaction_headers_df):
    transaction_headers_df.head(10)
    return


@app.cell
def _(mo):
    mo.md("""
    ### Transaction Details (New POS — 2017-04-01 onward)
    """)
    return


@app.cell
def _(transaction_details_df):
    transaction_details_df.head(10)
    return


@app.cell
def _(mo):
    mo.md("""
    ### Legacy Transactions (Old POS — before 2017-04-01)

    This flat table combines transaction header and line-item detail into a single row
    per item purchased. It represents data from the original POS system before the store
    adopted the new system on April 1, 2017.
    """)
    return


@app.cell
def _(legacy_transactions_df):
    legacy_transactions_df.head(10)
    return


@app.cell
def _(mo):
    mo.md("""
    ### Inventory
    """)
    return


@app.cell
def _():
    # inventory_df
    return


@app.cell
def _(mo):
    mo.md("""
    ### Product Descriptions (SCD Type 2)
    """)
    return


@app.cell
def _(product_descriptions_df):
    product_descriptions_df
    return


@app.cell
def _(mo):
    mo.md("""
    ### Product Prices (SCD Type 2)
    """)
    return


@app.cell
def _(product_prices_df):
    product_prices_df.head(15)
    return


@app.cell
def _(mo):
    mo.md("""
    ### Product Price History (SCD Type 2 Visualization)

    These charts demonstrate how the **Slowly Changing Dimension Type 2** pattern captures
    price evolution over time. Each product has multiple price records with
    `effective_date` / `expiration_date` windows — only one record per product is `is_current = True`.

    Each category has its own chart showing how retail prices change over time,
    making the discrete price transitions visible.
    """)
    return


@app.cell
def _(ITEM_CATALOG, np, pd, plt, product_prices_df):
    product_name_map = {item["product_id"]: item["name"] for item in ITEM_CATALOG}

    category_prefixes = {
        "SNK": "Snacks & Treats",
        "PNT": "Pantry Basics",
        "COF": "Local Coffee",
        "PRC": "Personal Care",
        "STN": "Stationery",
        "JRN": "Journals & Planners",
        "DCR": "Decor & Gifts",
        "SEA": "Seasonal Finds",
    }

    figs_scd = []
    for prefix_cat, category_name in category_prefixes.items():
        cat_products = [pid for pid in product_prices_df["product_id"].unique() if pid.startswith(prefix_cat)]
        if not cat_products:
            continue

        fig_cat, ax_cat = plt.subplots(figsize=(14, 6))
        colors_cat = plt.cm.tab10(np.linspace(0, 1, max(len(cat_products), 1)))

        for idx_price, pid in enumerate(cat_products):
            prod_prices = product_prices_df[product_prices_df["product_id"] == pid].sort_values("effective_date")
            label = product_name_map.get(pid, pid)

            dates_plot = []
            prices_plot = []
            for _, row in prod_prices.iterrows():
                eff = pd.Timestamp(row["effective_date"])
                dates_plot.append(eff)
                prices_plot.append(row["retail_price"])
                if row["expiration_date"] is not None:
                    exp = pd.Timestamp(row["expiration_date"])
                    dates_plot.append(exp)
                    prices_plot.append(row["retail_price"])
                else:
                    dates_plot.append(pd.Timestamp("2025-06-17"))
                    prices_plot.append(row["retail_price"])

            ax_cat.step(dates_plot, prices_plot, where="post", linewidth=2,
                        color=colors_cat[idx_price], label=label, alpha=0.85)
            for _, row in prod_prices.iterrows():
                marker = "o" if row["is_current"] else "s"
                ax_cat.scatter(pd.Timestamp(row["effective_date"]), row["retail_price"],
                              color=colors_cat[idx_price], s=40, zorder=5, marker=marker)

        ax_cat.set_xlabel("Date")
        ax_cat.set_ylabel("Retail Price ($)")
        ax_cat.set_title(f"SCD Type 2: {category_name} — Retail Price History")
        ax_cat.legend(loc="upper left", fontsize=8, ncol=2)
        ax_cat.spines["top"].set_visible(False)
        ax_cat.spines["right"].set_visible(False)
        ax_cat.grid(axis="y", alpha=0.3)
        plt.tight_layout()
        figs_scd.append(fig_cat)

    figs_scd
    return


@app.cell
def _(mo):
    mo.md("""
    ### Product Sale Frequency Weights by Year

    This visualization shows how the relative sale frequency of each product category
    shifts across the store's history. The weights determine how likely a product from
    each category is to appear in a transaction for a given year.

    - **2015-2019**: Personal Care, Stationery, Journals, and Decor dominated (core boutique appeal)
    - **2020**: A transition year — coffee rising, lifestyle categories dipping
    - **2021-2025**: Coffee became the top seller; Snacks/Pantry/Seasonal grew moderately
    """)
    return


@app.cell
def _(CATEGORY_FREQUENCY_WEIGHTS, np, plt):
    years_freq = list(range(2015, 2026))
    categories_freq = list(CATEGORY_FREQUENCY_WEIGHTS.keys())
    cat_labels = [c.value for c in categories_freq]

    color_map = {
        "Snacks & Treats": "#E8764D",
        "Pantry Basics": "#D4A03E",
        "Local Coffee": "#6B4226",
        "Personal Care": "#9B59B6",
        "Stationery": "#3498DB",
        "Journals & Planners": "#1ABC9C",
        "Decor & Gifts": "#E91E63",
        "Seasonal Finds": "#FF9800",
    }

    def _get_period(y):
        if y <= 2019:
            return "2015-2019"
        elif y == 2020:
            return "2020"
        return "2021-2025"

    fig_freq, ax_freq = plt.subplots(figsize=(14, 7))
    bar_width = 0.09
    x = np.arange(len(years_freq))

    for index, cat in enumerate(categories_freq):
        weights_by_year = [CATEGORY_FREQUENCY_WEIGHTS[cat][_get_period(y)] for y in years_freq]
        offset = (index - len(categories_freq) / 2) * bar_width + bar_width / 2
        ax_freq.bar(
            x + offset, weights_by_year, bar_width,
            label=cat.value, color=color_map[cat.value], alpha=0.85, edgecolor="white", linewidth=0.5
        )

    ax_freq.set_xlabel("Year")
    ax_freq.set_ylabel("Base Frequency Weight")
    ax_freq.set_title("Product Category Sale Frequency Weights Over Time")
    ax_freq.set_xticks(x)
    ax_freq.set_xticklabels([str(y) for y in years_freq])
    ax_freq.set_ylim(0, 1.05)
    ax_freq.legend(loc="upper left", fontsize=8, ncol=2)
    ax_freq.spines["top"].set_visible(False)
    ax_freq.spines["right"].set_visible(False)
    ax_freq.grid(axis="y", alpha=0.3)
    ax_freq.axvline(x=4.5, color="gray", linestyle="--", alpha=0.4)
    ax_freq.axvline(x=5.5, color="gray", linestyle="--", alpha=0.4)
    ax_freq.text(2, 1.0, "2015-2019", ha="center", fontsize=9, alpha=0.6, fontstyle="italic")
    ax_freq.text(5, 1.0, "2020", ha="center", fontsize=9, alpha=0.6, fontstyle="italic")
    ax_freq.text(8, 1.0, "2021-2025", ha="center", fontsize=9, alpha=0.6, fontstyle="italic")
    plt.tight_layout()
    fig_freq
    return


@app.cell
def _(ITEM_CATALOG, get_product_weights_for_year, np, pd, plt):
    rng_viz = np.random.default_rng(99)
    years_detail = list(range(2015, 2026))

    category_prefixes_freq = {
        "SNK": "Snacks & Treats",
        "PNT": "Pantry Basics",
        "COF": "Local Coffee",
        "PRC": "Personal Care",
        "STN": "Stationery",
        "JRN": "Journals & Planners",
        "DCR": "Decor & Gifts",
        "SEA": "Seasonal Finds",
    }

    color_map_detail = {
        "Snacks & Treats": "#E8764D",
        "Pantry Basics": "#D4A03E",
        "Local Coffee": "#6B4226",
        "Personal Care": "#9B59B6",
        "Stationery": "#3498DB",
        "Journals & Planners": "#1ABC9C",
        "Decor & Gifts": "#E91E63",
        "Seasonal Finds": "#FF9800",
    }

    # Compute aggregate category share per year (sum of normalized per-product weights)
    records = []
    for y in years_detail:
        weights = get_product_weights_for_year(ITEM_CATALOG, y, rng_viz)
        for idx, item in enumerate(ITEM_CATALOG):
            prefix = item["product_id"].split("-")[0]
            cat_name = category_prefixes_freq[prefix]
            records.append({"year": y, "category": cat_name, "weight": weights[idx]})

    df_weights = pd.DataFrame(records)
    cat_shares = df_weights.groupby(["year", "category"])["weight"].sum().unstack(fill_value=0)

    fig_area, ax_area = plt.subplots(figsize=(14, 6))
    cat_order = ["Local Coffee", "Snacks & Treats", "Pantry Basics", "Seasonal Finds",
                 "Personal Care", "Stationery", "Journals & Planners", "Decor & Gifts"]
    colors_area = [color_map_detail[c] for c in cat_order]

    ax_area.stackplot(
        years_detail, *[cat_shares[c].values for c in cat_order],
        labels=cat_order, colors=colors_area, alpha=0.85
    )
    ax_area.set_xlabel("Year")
    ax_area.set_ylabel("Share of Transaction Products")
    ax_area.set_title("Category Share of Product Selection Over Time (Stacked Area)")
    ax_area.set_xlim(2015, 2025)
    ax_area.set_ylim(0, 1)
    ax_area.legend(loc="center left", bbox_to_anchor=(1.01, 0.5), fontsize=8)
    ax_area.spines["top"].set_visible(False)
    ax_area.spines["right"].set_visible(False)
    ax_area.axvline(x=2019.5, color="white", linestyle="--", alpha=0.6)
    ax_area.axvline(x=2020.5, color="white", linestyle="--", alpha=0.6)
    plt.tight_layout()
    fig_area
    return


@app.cell
def _(mo):
    mo.md("""
    ### Email Campaigns
    """)
    return


@app.cell
def _(campaigns_df):
    campaigns_df.head(10)
    return


@app.cell
def _():
    return


@app.cell
def _(mo):
    mo.md("""
    ## Transaction Time Distribution

    These bar charts show when transactions occur throughout the day, split by
    weekday vs. weekend. The distributions are generated using a Gaussian mixture model
    (scikit-learn) with jitter to produce realistic shopping patterns.

    - **Weekdays**: Peaks at lunch (11am-12pm) and after work (5-7pm)
    - **Weekends**: Primary peak mid-morning to early afternoon (10am-2pm), secondary spike 3-6pm
    """)
    return


@app.cell
def _(np, plt, transaction_headers_df):
    weekday_txns = transaction_headers_df[~transaction_headers_df["is_weekend"]]["transaction_hour"]
    hours = np.arange(8, 21)
    hour_labels = [
        "8am", "9am", "10am", "11am", "12pm",
        "1pm", "2pm", "3pm", "4pm", "5pm", "6pm", "7pm", "8pm"
    ]

    weekday_counts = np.histogram(weekday_txns, bins=np.arange(8, 22))[0]

    fig_weekday, ax_weekday = plt.subplots(figsize=(10, 5))
    ax_weekday.bar(
        hours, weekday_counts, color="#4A90D9", edgecolor="#2C5F8A", alpha=0.85, width=0.8
    )
    ax_weekday.set_xlabel("Hour of Day")
    ax_weekday.set_ylabel("Number of Transactions")
    ax_weekday.set_title("Weekday Transaction Distribution")
    ax_weekday.set_xticks(hours)
    ax_weekday.set_xticklabels(hour_labels, rotation=45, ha="right")
    ax_weekday.spines["top"].set_visible(False)
    ax_weekday.spines["right"].set_visible(False)
    ax_weekday.axvspan(10.5, 12.5, alpha=0.08, color="orange", label="Lunch rush")
    ax_weekday.axvspan(16.5, 19.5, alpha=0.08, color="green", label="After-work rush")
    ax_weekday.legend(loc="upper left")
    plt.tight_layout()
    fig_weekday
    return


@app.cell
def _(np, plt, transaction_headers_df):
    weekend_txns = transaction_headers_df[transaction_headers_df["is_weekend"]]["transaction_hour"]
    hours_wknd = np.arange(8, 21)
    hour_labels_wknd = [
        "8am", "9am", "10am", "11am", "12pm",
        "1pm", "2pm", "3pm", "4pm", "5pm", "6pm", "7pm", "8pm"
    ]

    weekend_counts = np.histogram(weekend_txns, bins=np.arange(8, 22))[0]

    fig_weekend, ax_weekend = plt.subplots(figsize=(10, 5))
    ax_weekend.bar(
        hours_wknd, weekend_counts, color="#E8764D", edgecolor="#A3492E", alpha=0.85, width=0.8
    )
    ax_weekend.set_xlabel("Hour of Day")
    ax_weekend.set_ylabel("Number of Transactions")
    ax_weekend.set_title("Weekend Transaction Distribution")
    ax_weekend.set_xticks(hours_wknd)
    ax_weekend.set_xticklabels(hour_labels_wknd, rotation=45, ha="right")
    ax_weekend.spines["top"].set_visible(False)
    ax_weekend.spines["right"].set_visible(False)
    ax_weekend.axvspan(9.5, 14.5, alpha=0.08, color="orange", label="Morning/lunch shopping")
    ax_weekend.axvspan(14.5, 18.5, alpha=0.08, color="green", label="Afternoon browse")
    ax_weekend.legend(loc="upper left")
    plt.tight_layout()
    fig_weekend
    return


@app.cell
def _(mo):
    mo.md("""
    ## Transaction Volume Over Time

    These charts show how transaction volume is distributed across months and years.
    The data uses a Gaussian Mixture Model (scikit-learn) to produce realistic seasonal
    retail patterns:

    - **Jan/Feb**: Post-holiday lull, lowest volume
    - **Mar/Apr**: Spring pickup as weather improves
    - **May-Aug**: Peak summer season, highest in late July/early August
    - **Sep**: Slight back-to-routine slump
    - **Oct-Dec**: Holiday spending surge

    Years 2020-2021 reflect significantly lower volume (pandemic impact), while 2022-2025
    show full recovery with consistent seasonal patterns.
    """)
    return


@app.cell
def _(np, pd, plt, transaction_headers_df):
    txn_dates = pd.to_datetime(transaction_headers_df["transaction_date"])
    current_year = txn_dates.dt.year.max()
    last_year_mask = txn_dates.dt.year == current_year
    last_year_txns = txn_dates[last_year_mask]

    monthly_counts = last_year_txns.dt.month.value_counts().sort_index()
    all_months = pd.Series(0, index=range(1, 13))
    all_months.update(monthly_counts)

    month_labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

    fig_yearly, ax_yearly = plt.subplots(figsize=(11, 5))
    ax_yearly.bar(
        np.arange(1, 13), all_months.values, color="#6B9E6B", edgecolor="#4A7A4A",
        alpha=0.85, width=0.7
    )

    ax_yearly.axvspan(0.5, 2.5, alpha=0.06, color="blue", label="Post-holiday lull")
    ax_yearly.axvspan(2.5, 4.5, alpha=0.06, color="yellow", label="Spring pickup")
    ax_yearly.axvspan(4.5, 8.5, alpha=0.06, color="red", label="Summer peak")
    ax_yearly.axvspan(8.5, 9.5, alpha=0.06, color="gray", label="September slump")
    ax_yearly.axvspan(9.5, 12.5, alpha=0.06, color="green", label="Holiday surge")

    ax_yearly.set_xlabel("Month")
    ax_yearly.set_ylabel("Number of Transactions")
    ax_yearly.set_title(f"Monthly Transaction Distribution ({current_year})")
    ax_yearly.set_xticks(np.arange(1, 13))
    ax_yearly.set_xticklabels(month_labels)
    ax_yearly.spines["top"].set_visible(False)
    ax_yearly.spines["right"].set_visible(False)
    ax_yearly.legend(loc="upper left", fontsize=8)
    plt.tight_layout()
    fig_yearly
    return


@app.cell
def _(np, pd, plt, transaction_headers_df):
    txn_dates_all = pd.to_datetime(transaction_headers_df["transaction_date"])
    year_month = txn_dates_all.dt.to_period("M")
    monthly_all = year_month.value_counts().sort_index()

    fig_multi, ax_multi = plt.subplots(figsize=(14, 5))

    x_positions = np.arange(len(monthly_all))
    colors = []
    # for period in monthly_all.index:
    #     if period.year <= 2024:
    #         colors.append("#B0C4DE")
    #     else:
    #         colors.append("#4A90D9")

    for period in monthly_all.index:
        colors.append("#4A90D9")

    ax_multi.bar(x_positions, monthly_all.values, color=colors, edgecolor="none", alpha=0.85, width=0.9)

    # Add year separators and labels
    year_starts = []
    prev_year = None
    for i, period in enumerate(monthly_all.index):
        if period.year != prev_year:
            year_starts.append((i, period.year))
            if prev_year is not None:
                ax_multi.axvline(x=i - 0.5, color="gray", linestyle="--", alpha=0.3)
            prev_year = period.year

    y_top = ax_multi.get_ylim()[1] * 0.92
    for start_i, year in year_starts:
        ax_multi.text(start_i + 5.5, y_top, str(year),
                      ha="center", va="top", fontsize=10, fontweight="bold", alpha=0.6)

    tick_spacing = 6
    tick_positions = x_positions[::tick_spacing]
    tick_labels = [str(monthly_all.index[i]) for i in tick_positions]
    ax_multi.set_xticks(tick_positions)
    ax_multi.set_xticklabels(tick_labels, rotation=45, ha="right", fontsize=8)

    ax_multi.set_xlabel("Month")
    ax_multi.set_ylabel("Number of Transactions")
    ax_multi.set_title("Transaction Volume Over Time (2015-2025)")
    ax_multi.spines["top"].set_visible(False)
    ax_multi.spines["right"].set_visible(False)

    from matplotlib.patches import Patch
    # legend_elements = [
    #     Patch(facecolor="#B0C4DE", alpha=0.85, label="2020-2021 (reduced volume)"),
    #     Patch(facecolor="#4A90D9", alpha=0.85, label="2022-2025 (full volume)"),
    # ]
    # ax_multi.legend(handles=legend_elements, loc="upper left")
    plt.tight_layout()
    fig_multi
    return


@app.cell
def _(np, pd, plt, transaction_headers_df):
    txn_dates_rev = pd.to_datetime(transaction_headers_df["transaction_date"])
    transaction_headers_df_rev = transaction_headers_df.copy()
    transaction_headers_df_rev["year_month"] = txn_dates_rev.dt.to_period("M")
    monthly_revenue = transaction_headers_df_rev.groupby("year_month")["total"].sum().sort_index()

    fig_rev, ax_rev = plt.subplots(figsize=(14, 5))

    x_positions_rev = np.arange(len(monthly_revenue))
    ax_rev.bar(
        x_positions_rev, monthly_revenue.values,
        color="#6B9E6B", edgecolor="none", alpha=0.85, width=0.9
    )

    year_starts_rev = []
    prev_year_rev = None
    for j, period_rev in enumerate(monthly_revenue.index):
        if period_rev.year != prev_year_rev:
            year_starts_rev.append((j, period_rev.year))
            if prev_year_rev is not None:
                ax_rev.axvline(x=j - 0.5, color="gray", linestyle="--", alpha=0.3)
            prev_year_rev = period_rev.year

    y_top_rev = ax_rev.get_ylim()[1] * 0.92
    for start_j, year_rev in year_starts_rev:
        ax_rev.text(start_j + 5.5, y_top_rev, str(year_rev),
                    ha="center", va="top", fontsize=10, fontweight="bold", alpha=0.6)

    tick_spacing_rev = 6
    tick_positions_rev = x_positions_rev[::tick_spacing_rev]
    tick_labels_rev = [str(monthly_revenue.index[i]) for i in tick_positions_rev]
    ax_rev.set_xticks(tick_positions_rev)
    ax_rev.set_xticklabels(tick_labels_rev, rotation=45, ha="right", fontsize=8)

    ax_rev.set_xlabel("Month")
    ax_rev.set_ylabel("Revenue ($)")
    ax_rev.set_title("Monthly Revenue Over Time (2015-2025)")
    ax_rev.spines["top"].set_visible(False)
    ax_rev.spines["right"].set_visible(False)
    plt.tight_layout()
    fig_rev
    return


@app.cell
def _(mo):
    mo.md("""
    ## Promotion Impact on Transactions & Revenue

    This chart shows weekly transaction volume and revenue over the full dataset timeline,
    with vertical lines marking the start of each email campaign/promotion. This allows
    visual inspection of whether promotions correlate with spikes in activity.
    """)
    return


@app.cell
def _(campaigns_df, pd, plt, transaction_headers_df):
    txn_dates_promo = pd.to_datetime(transaction_headers_df["transaction_date"])
    transaction_headers_df_promo = transaction_headers_df.copy()
    transaction_headers_df_promo["transaction_date_dt"] = txn_dates_promo

    weekly_txn_count = transaction_headers_df_promo.set_index("transaction_date_dt").resample("W")["transaction_header_id"].count()
    weekly_revenue = transaction_headers_df_promo.set_index("transaction_date_dt").resample("W")["total"].sum()

    campaign_starts = pd.to_datetime(campaigns_df["start_date"]).sort_values().unique()

    fig_promo, (ax_promo_txn, ax_promo_rev) = plt.subplots(2, 1, figsize=(16, 9), sharex=True)

    ax_promo_txn.plot(weekly_txn_count.index, weekly_txn_count.values, color="#4A90D9", linewidth=1.2, alpha=0.9)
    ax_promo_txn.fill_between(weekly_txn_count.index, weekly_txn_count.values, alpha=0.15, color="#4A90D9")
    ax_promo_txn.set_ylabel("Transactions per Week")
    ax_promo_txn.set_title("Weekly Transactions & Revenue with Promotion Start Dates")
    ax_promo_txn.spines["top"].set_visible(False)
    ax_promo_txn.spines["right"].set_visible(False)
    ax_promo_txn.grid(axis="y", alpha=0.3)

    for camp_date in campaign_starts:
        ax_promo_txn.axvline(x=camp_date, color="#E74C3C", linestyle="--", alpha=0.35, linewidth=0.8)

    ax_promo_txn.axvline(x=campaign_starts[0], color="#E74C3C", linestyle="--", alpha=0.35, linewidth=0.8, label="Promotion start")
    ax_promo_txn.legend(loc="upper left", fontsize=9)

    ax_promo_rev.plot(weekly_revenue.index, weekly_revenue.values, color="#27AE60", linewidth=1.2, alpha=0.9)
    ax_promo_rev.fill_between(weekly_revenue.index, weekly_revenue.values, alpha=0.15, color="#27AE60")
    ax_promo_rev.set_xlabel("Date")
    ax_promo_rev.set_ylabel("Revenue per Week ($)")
    ax_promo_rev.spines["top"].set_visible(False)
    ax_promo_rev.spines["right"].set_visible(False)
    ax_promo_rev.grid(axis="y", alpha=0.3)

    for camp_date in campaign_starts:
        ax_promo_rev.axvline(x=camp_date, color="#E74C3C", linestyle="--", alpha=0.35, linewidth=0.8)

    plt.tight_layout()
    fig_promo
    return


@app.cell
def _(mo):
    mo.md("""
    <!-- ## Inventory vs. Transactions Consistency Check

    This visualization reconstructs what inventory levels *should* be over time based on
    transaction line items. For each product, it assumes an initial stock equal to
    `current_quantity + total_units_sold` (i.e., what stock must have existed to support
    all recorded sales while ending at the current snapshot). It then decrements by each
    sale chronologically.

    **What to look for:**
    - If the reconstructed ending inventory matches `current_quantity`, the data is consistent.
    - If a product's reconstructed inventory goes negative, more units were sold than could
      have existed — indicating transactions and inventory are not linked.
    - The red dashed line shows the static `current_quantity` from the inventory table for comparison. -->
    """)
    return


@app.cell
def _():
    # txn_with_dates = transaction_details_df.merge(
    #     transaction_headers_df[["transaction_header_id", "transaction_date"]],
    #     on="transaction_header_id",
    # )
    # txn_with_dates["transaction_date"] = pd.to_datetime(txn_with_dates["transaction_date"])

    # product_sales = txn_with_dates.groupby("product_id")["quantity"].sum().sort_values(ascending=False)
    # top_products = product_sales.head(8).index.tolist()

    # product_name_map_inv = {item["product_id"]: item["name"] for item in ITEM_CATALOG}
    # inv_qty_map = dict(zip(inventory_df["product_id"], inventory_df["current_quantity"]))

    # fig_inv, axes_inv = plt.subplots(4, 2, figsize=(16, 14))
    # axes_inv = axes_inv.flatten()

    # mismatches = []

    # for prod_idx, prod_id in enumerate(top_products):
    #     ax = axes_inv[prod_idx]
    #     prod_txns = txn_with_dates[txn_with_dates["product_id"] == prod_id].sort_values("transaction_date")

    #     total_sold = prod_txns["quantity"].sum()
    #     current_qty = inv_qty_map.get(prod_id, 0)
    #     initial_stock = current_qty + total_sold

    #     cumulative_sold = prod_txns["quantity"].cumsum()
    #     running_inventory = initial_stock - cumulative_sold.values

    #     ax.plot(prod_txns["transaction_date"].values, running_inventory, color="#4A90D9", linewidth=1.0, alpha=0.85)
    #     ax.axhline(y=current_qty, color="#E74C3C", linestyle="--", linewidth=1.5, alpha=0.7, label=f"Snapshot qty: {current_qty}")
    #     ax.axhline(y=0, color="black", linestyle="-", linewidth=0.5, alpha=0.3)

    #     ending_reconstructed = running_inventory[-1] if len(running_inventory) > 0 else initial_stock
    #     goes_negative = (running_inventory < 0).any() if len(running_inventory) > 0 else False

    #     if goes_negative:
    #         ax.fill_between(
    #             prod_txns["transaction_date"].values,
    #             running_inventory,
    #             0,
    #             where=(running_inventory < 0),
    #             color="#E74C3C",
    #             alpha=0.2,
    #             label="Negative inventory",
    #         )

    #     match_status = "MATCH" if abs(ending_reconstructed - current_qty) < 1 else "MISMATCH"
    #     mismatches.append({
    #         "product_id": prod_id,
    #         "name": product_name_map_inv.get(prod_id, prod_id),
    #         "total_sold": total_sold,
    #         "current_qty": current_qty,
    #         "reconstructed_end": ending_reconstructed,
    #         "status": match_status,
    #         "goes_negative": goes_negative,
    #     })

    #     ax.set_title(f"{product_name_map_inv.get(prod_id, prod_id)} ({prod_id})", fontsize=9, fontweight="bold")
    #     ax.set_ylabel("Units")
    #     ax.legend(loc="upper right", fontsize=7)
    #     ax.spines["top"].set_visible(False)
    #     ax.spines["right"].set_visible(False)
    #     ax.grid(axis="y", alpha=0.3)

    # for ax in axes_inv:
    #     ax.set_xlabel("Date", fontsize=8)

    # plt.suptitle("Reconstructed Inventory Over Time (Top 8 Products by Sales Volume)", fontsize=12, fontweight="bold", y=1.01)
    # plt.tight_layout()
    # fig_inv
    return


@app.cell
def _():
    # mismatch_df = pd.DataFrame(mismatches)

    # n_match = (mismatch_df["status"] == "MATCH").sum()
    # n_mismatch = (mismatch_df["status"] == "MISMATCH").sum()
    # n_negative = mismatch_df["goes_negative"].sum()

    # table_rows = "| Product ID | Name | Total Sold | Current Qty | Reconstructed End | Status |\n|---|---|---|---|---|---|\n"
    # for r_idx in range(len(mismatch_df)):
    #     r = mismatch_df.iloc[r_idx]
    #     table_rows += f"| {r['product_id']} | {r['name']} | {r['total_sold']} | {r['current_qty']} | {r['reconstructed_end']} | {r['status']} |\n"
    # summary_table = table_rows

    # mo.md(f"""
    # ### Consistency Summary (Top 8 Products)

    # | Check | Result |
    # |-------|--------|
    # | Products matching | **{n_match}** / {len(mismatch_df)} |
    # | Products mismatched | **{n_mismatch}** / {len(mismatch_df)} |
    # | Products going negative | **{n_negative}** / {len(mismatch_df)} |

    # **Note:** The reconstruction assumes `initial_stock = current_quantity + total_units_sold`.
    # By construction this always ends at `current_quantity` — but if the static inventory snapshot
    # was generated independently of transactions (as it currently is), the `current_quantity` values
    # are arbitrary and don't reflect actual sell-through. The key signal is whether products go
    # negative during the timeline when starting from a *reasonable* initial stock.

    # {summary_table}
    # """)
    return


@app.cell
def _(mo):
    mo.md("""
    ## Summary Statistics

    Quick overview of the generated dataset for validation.
    """)
    return


@app.cell
def _(
    campaigns_df,
    customers_df,
    legacy_transactions_df,
    mo,
    product_descriptions_df,
    product_prices_df,
    transaction_details_df,
    transaction_headers_df,
):
    stats = mo.md(
        f"""
        | Metric | Value |
        |--------|-------|
        | Total Customers | {len(customers_df)} |
        | Online Customers | {customers_df['is_online_customer'].sum()} ({customers_df['is_online_customer'].mean()*100:.1f}%) |
        | In-Store Customers | {customers_df['is_instore_customer'].sum()} ({customers_df['is_instore_customer'].mean()*100:.1f}%) |
        | Both Online & In-Store | {(customers_df['is_online_customer'] & customers_df['is_instore_customer']).sum()} ({(customers_df['is_online_customer'] & customers_df['is_instore_customer']).mean()*100:.1f}%) |
        | Loyalty Members | {customers_df['loyalty_member'].sum()} ({customers_df['loyalty_member'].mean()*100:.1f}%) |
        | Customers with Email | {customers_df['email_address'].notna().sum()} ({customers_df['email_address'].notna().mean()*100:.1f}%) |
        | Legacy Transactions (Old POS, pre-2017-04-01) | {len(legacy_transactions_df)} rows |
        | New POS Transactions (2017-04-01+) | {len(transaction_headers_df)} headers |
        | New POS Line Items | {len(transaction_details_df)} |
        | Online Transactions (new POS) | {transaction_headers_df['is_online'].sum()} ({transaction_headers_df['is_online'].mean()*100:.1f}%) |
        | Avg Transaction Total (new POS) | ${transaction_headers_df['total'].mean():.2f} |
        | Transactions with Promo (new POS) | {transaction_headers_df['promotion_code'].notna().sum()} ({transaction_headers_df['promotion_code'].notna().mean()*100:.1f}%) |
        | Product Description Records | {len(product_descriptions_df)} |
        | Product Price Snapshots | {len(product_prices_df)} |
        | Total Campaigns | {len(campaigns_df)} |
        | Avg Open Rate | {campaigns_df['open_rate'].mean()*100:.1f}% |
        | Avg Click-Through Rate | {campaigns_df['click_through_rate'].mean()*100:.1f}% |
        """
    )
    stats
    return


@app.cell
def _(mo):
    mo.md("""
    ## Export Data

    Use the functions below to export generated data to CSV or Parquet for use in dashboards.
    """)
    return


@app.cell
def _(
    campaigns_df,
    customers_df,
    legacy_transactions_df,
    product_descriptions_df,
    product_prices_df,
    transaction_details_df,
    transaction_headers_df,
):
    def export_to_csv(output_dir: str = "./data") -> None:
        """Export all DataFrames to CSV files in the specified directory."""
        import os

        os.makedirs(output_dir, exist_ok=True)
        customers_df.to_csv(f"{output_dir}/customers.csv", index=False)
        legacy_transactions_df.to_csv(f"{output_dir}/legacy_transactions.csv", index=False)
        transaction_headers_df.to_csv(f"{output_dir}/transaction_headers.csv", index=False)
        transaction_details_df.to_csv(f"{output_dir}/transaction_details.csv", index=False)
        # inventory_df.to_csv(f"{output_dir}/inventory.csv", index=False)
        campaigns_df.to_csv(f"{output_dir}/campaigns.csv", index=False)
        product_descriptions_df.to_csv(f"{output_dir}/product_descriptions.csv", index=False)
        product_prices_df.to_csv(f"{output_dir}/product_prices.csv", index=False)

    def export_to_parquet(output_dir: str = "./data") -> None:
        """Export all DataFrames to Parquet files for efficient analytics."""
        import os

        os.makedirs(output_dir, exist_ok=True)
        customers_df.to_parquet(f"{output_dir}/customers.parquet", index=False)
        legacy_transactions_df.to_parquet(f"{output_dir}/legacy_transactions.parquet", index=False)
        transaction_headers_df.to_parquet(f"{output_dir}/transaction_headers.parquet", index=False)
        transaction_details_df.to_parquet(f"{output_dir}/transaction_details.parquet", index=False)
        # inventory_df.to_parquet(f"{output_dir}/inventory.parquet", index=False)
        campaigns_df.to_parquet(f"{output_dir}/campaigns.parquet", index=False)
        product_descriptions_df.to_parquet(f"{output_dir}/product_descriptions.parquet", index=False)
        product_prices_df.to_parquet(f"{output_dir}/product_prices.parquet", index=False)

    return


if __name__ == "__main__":
    app.run()
