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
    import os
    from pathlib import Path

    return Path, mo, os


@app.cell
def _(mo):
    mo.md("""
    # Export Retail Data to CSV

    This notebook runs the data generation notebook (`retail_data_model.py`) as a script
    and exports all generated DataFrames to CSV files in the `./data` directory.

    Use the sliders below to control how much data is generated.
    """)
    return


@app.cell
def _(mo):
    num_customers_slider = mo.ui.slider(
        start=50, stop=1000, step=50, value=200, label="Number of Customers"
    )
    num_transactions_slider = mo.ui.slider(
        start=500, stop=10000, step=500, value=3000, label="Number of Transactions"
    )
    output_dir_input = mo.ui.text(value="./data", label="Output directory")
    mo.vstack([num_customers_slider, num_transactions_slider, output_dir_input])
    return num_customers_slider, num_transactions_slider, output_dir_input


@app.cell
def _(
    Path,
    mo,
    num_customers_slider,
    num_transactions_slider,
    os,
    output_dir_input,
):
    import pandas as pd
    from retail_data_model import app as data_app

    mo.output.append(mo.md("Running data generation notebook..."))

    _outputs, defs = data_app.run()

    generate_customers = defs["generate_customers"]
    generate_transactions = defs["generate_transactions"]
    generate_email_campaigns = defs["generate_email_campaigns"]
    generate_product_scd = defs["generate_product_scd"]

    num_customers = num_customers_slider.value
    num_transactions = num_transactions_slider.value

    customers = generate_customers(num_customers)
    customer_ids = [c.customer_id for c in customers]
    headers, details, legacy_transactions = generate_transactions(num_transactions, customer_ids)
    campaigns = generate_email_campaigns(num_customers)
    product_descriptions, product_prices = generate_product_scd()

    customers_df = pd.DataFrame([c.model_dump() for c in customers])
    transaction_headers_df = pd.DataFrame([h.model_dump() for h in headers])
    transaction_details_df = pd.DataFrame([d.model_dump() for d in details])
    legacy_transactions_df = pd.DataFrame([lt.model_dump() for lt in legacy_transactions])
    campaigns_df = pd.DataFrame([camp.model_dump() for camp in campaigns])
    product_descriptions_df = pd.DataFrame([d.model_dump() for d in product_descriptions])
    product_prices_df = pd.DataFrame([p.model_dump() for p in product_prices])

    output_dir = output_dir_input.value
    os.makedirs(output_dir, exist_ok=True)

    customers_df.to_csv(Path(output_dir) / "customers.csv", index=False)
    legacy_transactions_df.to_csv(Path(output_dir) / "legacy_transactions.csv", index=False)
    transaction_headers_df.to_csv(Path(output_dir) / "transaction_headers.csv", index=False)
    transaction_details_df.to_csv(Path(output_dir) / "transaction_details.csv", index=False)
    campaigns_df.to_csv(Path(output_dir) / "campaigns.csv", index=False)
    product_descriptions_df.to_csv(Path(output_dir) / "product_descriptions.csv", index=False)
    product_prices_df.to_csv(Path(output_dir) / "product_prices.csv", index=False)

    file_summary = []
    for f in sorted(Path(output_dir).glob("*.csv")):
        size_kb = f.stat().st_size / 1024
        file_summary.append(f"| {f.name} | {size_kb:.1f} KB |")

    table = "| File | Size |\n|------|------|\n" + "\n".join(file_summary)

    mo.md(f"""
    **Export complete!** Generated {num_customers} customers and {num_transactions} transactions.

    Files written to `{output_dir}/`:

    {table}
    """)
    return


if __name__ == "__main__":
    app.run()
