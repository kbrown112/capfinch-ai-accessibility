import marimo

__generated_with = "0.23.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import pandas as pd

    return (pd,)


@app.cell
def _(pd):
    legacy_transactions_df = pd.read_csv("data/legacy_transactions.csv", converters={'product_id': pd.eval, 'product_name': pd.eval, 'quantity': pd.eval, 'unit_price': pd.eval}) 
    transactions_details_df = pd.read_csv("data/transaction_details.csv") 
    transactions_headers_df = pd.read_csv("data/transaction_headers.csv")
    product_description_df = pd.read_csv("data/product_descriptions.csv")
    customers_df = pd.read_csv("data/customers.csv")
    return (
        customers_df,
        legacy_transactions_df,
        product_description_df,
        transactions_details_df,
        transactions_headers_df,
    )


@app.cell
def _(legacy_transactions_df):
    legacy_transactions_df.head(1)
    return


@app.cell
def _(transactions_headers_df):
    transactions_headers_df.head(5)
    return


@app.cell
def _(transactions_details_df):
    transactions_details_df.head(5)
    return


@app.cell
def _(product_description_df):
    product_description_df.head(4)
    return


@app.cell
def _(legacy_transactions_df):
    legacy_transactions_df.rename(columns={'line_total': 'transaction_total'}, inplace=True)
    return


@app.cell
def _(legacy_transactions_df):
    legacy_transactions_df.rename(columns={'line_total': 'transaction_total'}) # rename line_total to transaction_total
    legacy_transactions_df['tax_rate'] = 0.07 # add a tax rate column
    legacy_transactions_df['is_legacy_transaction'] = True

    legacy_transactions_df.head(1)
    return


@app.cell
def _():
    # goal: make legacy transactions look like transaction headers and details
    # 1. create new "headers" table with just that information
    # 2. create new "details" table by creating an individual row for each transaction and product pairing
    # 2a. for each row in the legacy_transactions table, create a new row in the new "details" table; then go through each product_id item in the list and create a new row for each item with the corresponding name and quantity
    return


@app.cell
def _(legacy_transactions_df):
    legacy_transactions_df_temp = legacy_transactions_df.explode(['product_id', 'product_name', 'quantity', 'unit_price']).reset_index(drop=True)
    return (legacy_transactions_df_temp,)


@app.cell
def _(legacy_transactions_df_temp):
    # Create a NEW dataframe (don't mutate the one from the cell above) and RETURN it,
    # so marimo tracks it and the added columns persist to downstream cells.
    legacy_transactions_df_full = legacy_transactions_df_temp.copy()
    legacy_transactions_df_full['total_items'] = legacy_transactions_df_full.groupby('transaction_id')['quantity'].transform('sum')
    legacy_transactions_df_full['is_online'] = False

    legacy_transactions_df_full.head(10)
    return (legacy_transactions_df_full,)


@app.cell
def _(
    legacy_transactions_df_full,
    pd,
    product_description_df,
    transactions_details_df,
    transactions_headers_df,
):
    # calculate transaction total for each transaction in transaction_details
    transactions_details_df['transaction_total'] = transactions_details_df.groupby('transaction_header_id')['line_total'].transform('sum')
    transactions_details_df['is_legacy_transaction'] = False

    # join transaction_details and product_descriptions
    transactions_products_df = pd.merge(transactions_details_df, product_description_df, on="product_id", how='inner')
    transactions_df = pd.merge(transactions_products_df, transactions_headers_df, on="transaction_header_id", how='inner')

    # join legacy transactions to product details as well
    legacy_transactions_df_temp_merge = pd.merge(legacy_transactions_df_full, product_description_df, on="product_id", how='outer')

    legacy_transactions_df_temp_merge.head(5)
    return legacy_transactions_df_temp_merge, transactions_df


@app.cell
def _(legacy_transactions_df_temp_merge, transactions_df):
    transactions_df_processed = transactions_df[["transaction_header_id", "product_id", "quantity", "unit_price", "transaction_total", "name", "category", "customer_id", "transaction_date", "transaction_time", "is_online", "payment_method", "total_items", "tax_rate", "tax", "promotion_code", "discount_percentage"]]

    legacy_transactions_df_processed = legacy_transactions_df_temp_merge[["transaction_id", "product_id", "quantity", "unit_price", "transaction_total", "name", "category", "customer_id", "transaction_date", "transaction_time", "is_online", "payment_method", "total_items", "tax_rate", "tax", "promotion_code", "discount_percentage"]]
    return legacy_transactions_df_processed, transactions_df_processed


@app.cell
def _(legacy_transactions_df_processed, pd, transactions_df_processed):
    transactions_all_df = pd.concat([legacy_transactions_df_processed, transactions_df_processed], axis=0)
    return (transactions_all_df,)


@app.cell
def _(transactions_all_df):
    transactions_all_df.head(5)
    return


@app.cell
def _(transactions_all_df):
    transactions_all_df.sample(10)
    return


@app.cell
def _(customers_df, pd, transactions_all_df):
    customer_insights = pd.merge(transactions_all_df, customers_df, on='customer_id', how='inner')

    # Line-level revenue = quantity * unit_price. This is the safe spend measure:
    # transaction_total is repeated on every line item, so summing it would
    # multiply a customer's spend by their number of line items.
    customer_insights['line_revenue'] = (
        pd.to_numeric(customer_insights['quantity'])
        * pd.to_numeric(customer_insights['unit_price'])
    )

    # One unified transaction id so we can count distinct transactions across
    # both POS eras (legacy uses transaction_id, new POS uses transaction_header_id).
    customer_insights['txn_uid'] = customer_insights['transaction_header_id'].fillna(
        customer_insights['transaction_id']
    )
    customer_insights['year'] = pd.to_datetime(customer_insights['transaction_date']).dt.year
    return (customer_insights,)


@app.cell
def _(customer_insights):
    # --- Lifetime customer ranking (one row per customer) ---
    def _assign_segment(percentile):
        if percentile >= 0.80:
            return "Best (Top 20%)"
        elif percentile >= 0.60:
            return "High"
        elif percentile >= 0.40:
            return "Mid"
        elif percentile >= 0.20:
            return "Low"
        return "Worst (Bottom 20%)"

    customer_rankings_df = customer_insights.groupby('customer_id').agg(
        first_name=('first_name', 'first'),
        last_name=('last_name', 'first'),
        loyalty_member=('loyalty_member', 'first'),
        total_spend=('line_revenue', 'sum'),
        total_units=('quantity', 'sum'),
        total_transactions=('txn_uid', 'nunique'),
        first_purchase=('transaction_date', 'min'),
        last_purchase=('transaction_date', 'max'),
    ).reset_index()

    customer_rankings_df['total_spend'] = customer_rankings_df['total_spend'].round(2)
    customer_rankings_df['avg_transaction_value'] = (
        customer_rankings_df['total_spend'] / customer_rankings_df['total_transactions']
    ).round(2)

    customer_rankings_df['spend_rank'] = (
        customer_rankings_df['total_spend'].rank(ascending=False, method='min').astype(int)
    )
    customer_rankings_df['spend_percentile'] = customer_rankings_df['total_spend'].rank(pct=True)
    customer_rankings_df['segment'] = customer_rankings_df['spend_percentile'].apply(_assign_segment)
    customer_rankings_df['spend_percentile'] = customer_rankings_df['spend_percentile'].round(4)

    customer_rankings_df = customer_rankings_df.sort_values('spend_rank').reset_index(drop=True)
    customer_rankings_df.head(10)
    return (customer_rankings_df,)


@app.cell
def _(customer_insights):
    # --- Customer ranking by year (one row per customer per year) ---
    # Long format so Power BI can slice/trend "best customers" across the 10 years.
    customer_rankings_by_year_df = customer_insights.groupby(
        ['customer_id', 'year'], as_index=False
    ).agg(
        first_name=('first_name', 'first'),
        last_name=('last_name', 'first'),
        total_spend=('line_revenue', 'sum'),
        total_units=('quantity', 'sum'),
        total_transactions=('txn_uid', 'nunique'),
    )
    customer_rankings_by_year_df['total_spend'] = customer_rankings_by_year_df['total_spend'].round(2)

    # Rank customers WITHIN each year (rank 1 = best customer that year).
    customer_rankings_by_year_df['spend_rank_in_year'] = (
        customer_rankings_by_year_df.groupby('year')['total_spend']
        .rank(ascending=False, method='min')
        .astype(int)
    )
    customer_rankings_by_year_df = customer_rankings_by_year_df.sort_values(
        ['year', 'spend_rank_in_year']
    ).reset_index(drop=True)
    customer_rankings_by_year_df.head(10)
    return (customer_rankings_by_year_df,)


@app.cell
def _(
    Path,
    customer_rankings_by_year_df,
    customer_rankings_df,
    os,
    output_dir_input,
):
    cust_out_dir = output_dir_input.value
    os.makedirs(cust_out_dir, exist_ok=True)

    customer_rankings_df.to_csv(Path(cust_out_dir) / "customer_rankings.csv", index=False)
    customer_rankings_by_year_df.to_csv(
        Path(cust_out_dir) / "customer_rankings_by_year.csv", index=False
    )
    return


@app.cell
def _():
    import marimo as mo
    import os
    from pathlib import Path

    return Path, mo, os


@app.cell
def _(mo):
    output_dir_input = mo.ui.text(value="./data", label="Output directory")
    return (output_dir_input,)


@app.cell
def _(Path, os, output_dir_input, transactions_all_df):
    output_dir = output_dir_input.value
    os.makedirs(output_dir, exist_ok=True)

    transactions_all_df.to_csv(Path(output_dir) / "transactions_all_processed.csv", index=False)
    return


@app.cell
def _(mo):
    mo.md("""
    ## Reconstructing Inventory from Transactions

    The store never tracked inventory, so everything here is pieced together from the
    transaction line items. It's important to be honest about what the transactions can
    and cannot tell us:

    **Transactions only record *outflows* (sales).** There is no record of *inflows* —
    no opening stock, no deliveries, no restock/reorder events. That splits the work
    into two tiers:

    ### Tier 1 — Measured (no assumptions)
    These come straight from the data and are exact:
    - **Units sold** per product per day
    - **Cumulative units sold** (running depletion) per product
    - **Best / worst sellers** by units and by revenue

    ### Tier 2 — Modeled (explicit, tunable assumptions)
    To show *stock on hand over time* we must invent the missing inflow side. We use a
    standard **periodic order-up-to (par) replenishment model**:

    1. Each month is a replenishment cycle. At the start of a cycle the store is assumed
       to restock **up to a par level**.
    2. The par level is `coverage × trailing 3-month average monthly demand`, where
       `coverage` is the slider below. Using *trailing* demand means the par for a month
       is set only from *past* sales — no peeking at the future.
    3. Within the cycle, estimated stock depletes from par by that cycle's cumulative sales.

    ### About stock-out frequency (read this)
    **True stock-outs are not recoverable from this data.** Every recorded sale *did*
    happen, so by definition the item was in stock at that moment. A product with zero
    sales on some day could be out of stock *or* simply not in demand — the transactions
    can't distinguish the two. So `is_estimated_stockout` below is a **modeled risk
    proxy**, not observed fact: it flags days where, *had* the store only stocked up to
    the modeled par, actual sales would have exhausted it. Treat it as "stock-out risk,"
    and label it that way in Power BI.

    The primary deliverable is one tidy long table — `inventory_timeseries.csv` — at the
    `(product_id, date)` grain. From that single view Power BI can show inventory per
    product, roll up by category, rank best/worst sellers, and count stock-out-risk
    cycles.
    """)
    return


@app.cell
def _():
    import numpy as np
    import matplotlib.pyplot as plt

    return np, plt


@app.cell
def _(pd, transactions_all_df):
    # --- TIER 1 (MEASURED): daily units sold per product, no assumptions ---
    txn_lines = transactions_all_df.copy()
    txn_lines["date"] = pd.to_datetime(txn_lines["transaction_date"])
    txn_lines["quantity"] = pd.to_numeric(txn_lines["quantity"])
    txn_lines["unit_price"] = pd.to_numeric(txn_lines["unit_price"])

    daily_sales = (
        txn_lines.groupby(["product_id", "name", "category", "date"], as_index=False)["quantity"]
        .sum()
        .rename(columns={"quantity": "units_sold"})
    )
    daily_sales.head(10)
    return daily_sales, txn_lines


@app.cell
def _(mo):
    coverage_slider = mo.ui.slider(
        start=0.5, stop=4.0, step=0.5, value=1.5,
        label="Restock coverage (months of trailing demand held as par stock)",
    )
    coverage_slider
    return (coverage_slider,)


@app.cell
def _(daily_sales, pd):
    # --- Build a continuous daily grid, one row per (product, day) ---
    # Each product's timeline starts at its first observed sale: we have no
    # evidence it was stocked before that, so we don't invent inventory there.
    first_sale = daily_sales.groupby("product_id")["date"].min()
    global_end = daily_sales["date"].max()
    product_meta = daily_sales[["product_id", "name", "category"]].drop_duplicates("product_id")

    grid_frames = []
    for pid, start in first_sale.items():
        product_dates = pd.date_range(start, global_end, freq="D")
        grid_frames.append(pd.DataFrame({"product_id": pid, "date": product_dates}))
    grid = pd.concat(grid_frames, ignore_index=True)

    grid = grid.merge(product_meta, on="product_id", how="left")
    grid = grid.merge(
        daily_sales[["product_id", "date", "units_sold"]],
        on=["product_id", "date"], how="left",
    )
    grid["units_sold"] = grid["units_sold"].fillna(0).astype(int)
    grid["cycle"] = grid["date"].dt.to_period("M")
    grid = grid.sort_values(["product_id", "date"]).reset_index(drop=True)
    grid.head(10)
    return (grid,)


@app.cell
def _(coverage_slider, grid, np):
    # --- TIER 2 (MODELED): order-up-to par replenishment ---
    coverage = coverage_slider.value

    # Monthly demand per product, then the trailing 3-month average.
    monthly = (
        grid.groupby(["product_id", "cycle"], as_index=False)["units_sold"]
        .sum()
        .rename(columns={"units_sold": "month_demand"})
        .sort_values(["product_id", "cycle"])
    )
    # shift(1) => par for a month is set from PAST months only (no lookahead).
    monthly["trailing_avg"] = monthly.groupby("product_id")["month_demand"].transform(
        lambda s: s.shift(1).rolling(3, min_periods=1).mean()
    )
    # First active month has no history: fall back to its own demand.
    monthly["trailing_avg"] = monthly["trailing_avg"].fillna(monthly["month_demand"])
    monthly["par_level"] = np.ceil(coverage * monthly["trailing_avg"]).clip(lower=1).astype(int)

    inv = grid.merge(
        monthly[["product_id", "cycle", "par_level"]], on=["product_id", "cycle"], how="left"
    ).sort_values(["product_id", "date"]).reset_index(drop=True)

    # Estimated stock depletes from par by cumulative sales within the cycle.
    inv["units_sold_this_cycle"] = inv.groupby(["product_id", "cycle"])["units_sold"].cumsum()
    inv["est_units_on_hand"] = (inv["par_level"] - inv["units_sold_this_cycle"]).clip(lower=0)
    inv["is_estimated_stockout"] = inv["units_sold_this_cycle"] >= inv["par_level"]
    inv["cumulative_units_sold"] = inv.groupby("product_id")["units_sold"].cumsum()

    inventory_timeseries_df = inv[[
        "date", "product_id", "name", "category",
        "units_sold", "cumulative_units_sold",
        "par_level", "units_sold_this_cycle",
        "est_units_on_hand", "is_estimated_stockout",
    ]]
    inventory_timeseries_df.head(20)
    return (inventory_timeseries_df,)


@app.cell
def _(inventory_timeseries_df, txn_lines):
    # --- Best / worst sellers + modeled stock-out-risk frequency (per product) ---
    its = inventory_timeseries_df.copy()
    its["cycle"] = its["date"].dt.to_period("M")

    stockout_by_cycle = its.groupby(["product_id", "cycle"])["is_estimated_stockout"].any()
    stockout_freq = stockout_by_cycle.groupby("product_id").agg(
        stockout_months="sum", total_months="count"
    )
    stockout_freq["stockout_rate"] = (
        stockout_freq["stockout_months"] / stockout_freq["total_months"]
    ).round(3)

    units_by_prod = its.groupby(["product_id", "name", "category"], as_index=False)["units_sold"].sum()
    rev_by_prod = (
        txn_lines.assign(revenue=txn_lines["quantity"] * txn_lines["unit_price"])
        .groupby("product_id", as_index=False)["revenue"]
        .sum()
    )
    rev_by_prod["revenue"] = rev_by_prod["revenue"].round(2)

    product_sales_summary_df = (
        units_by_prod.merge(rev_by_prod, on="product_id", how="left")
        .merge(
            stockout_freq.reset_index()[["product_id", "stockout_months", "total_months", "stockout_rate"]],
            on="product_id", how="left",
        )
        .sort_values("units_sold", ascending=False)
        .reset_index(drop=True)
    )
    product_sales_summary_df["sales_rank"] = (
        product_sales_summary_df["units_sold"].rank(ascending=False, method="min").astype(int)
    )
    product_sales_summary_df
    return (product_sales_summary_df,)


@app.cell
def _(mo):
    mo.md("""
    ### Validation charts (the real visualization happens in Power BI)

    These matplotlib charts are just a sanity check on the reconstruction. Below: the
    modeled sawtooth on-hand curve for the top sellers (red marks = estimated stock-out
    -risk days), and the best/worst seller ranking.
    """)
    return


@app.cell
def _(inventory_timeseries_df, plt):
    top_ids = (
        inventory_timeseries_df.groupby("product_id")["units_sold"].sum()
        .sort_values(ascending=False).head(4).index.tolist()
    )

    fig_inv, axes_inv = plt.subplots(4, 1, figsize=(14, 12), sharex=True)
    for ax_inv, pid_inv in zip(axes_inv, top_ids):
        prod = inventory_timeseries_df[inventory_timeseries_df["product_id"] == pid_inv]
        prod_name = prod["name"].iloc[0]
        ax_inv.plot(prod["date"], prod["est_units_on_hand"], color="#4A90D9", linewidth=0.8)
        stockouts = prod[prod["is_estimated_stockout"]]
        ax_inv.scatter(stockouts["date"], [0] * len(stockouts), color="#E74C3C", s=6,
                       label="Est. stock-out-risk day")
        ax_inv.set_title(f"{prod_name} ({pid_inv}) — Estimated Units On Hand", fontsize=9, fontweight="bold")
        ax_inv.set_ylabel("Units")
        ax_inv.spines["top"].set_visible(False)
        ax_inv.spines["right"].set_visible(False)
        ax_inv.grid(axis="y", alpha=0.3)
        ax_inv.legend(loc="upper right", fontsize=7)
    axes_inv[-1].set_xlabel("Date")
    plt.tight_layout()
    fig_inv
    return


@app.cell
def _(plt, product_sales_summary_df):
    ranked = product_sales_summary_df.sort_values("units_sold", ascending=False)
    top10 = ranked.head(10)
    bot10 = ranked.tail(10)

    fig_bw, (ax_top, ax_bot) = plt.subplots(1, 2, figsize=(16, 6))
    ax_top.barh(top10["name"][::-1], top10["units_sold"][::-1], color="#27AE60", alpha=0.85)
    ax_top.set_title("Top 10 Best Sellers (Total Units)")
    ax_top.set_xlabel("Units Sold")
    ax_bot.barh(bot10["name"][::-1], bot10["units_sold"][::-1], color="#E8764D", alpha=0.85)
    ax_bot.set_title("Bottom 10 Worst Sellers (Total Units)")
    ax_bot.set_xlabel("Units Sold")
    for ax_bw in (ax_top, ax_bot):
        ax_bw.spines["top"].set_visible(False)
        ax_bw.spines["right"].set_visible(False)
        ax_bw.grid(axis="x", alpha=0.3)
    plt.tight_layout()
    fig_bw
    return


@app.cell
def _(mo):
    mo.md("""
    ### Export the inventory view for Power BI

    - **`inventory_timeseries.csv`** — the main view, one row per product per day.
      Supports every requested visual: filter to one `product_id` for individual
      inventory, sum `est_units_on_hand` grouped by `category` + `date` for category
      rollups, and count cycles where `is_estimated_stockout` is true for stock-out-risk.
    - **`product_sales_summary.csv`** — convenience rollup for best/worst rankings and
      per-product stock-out-risk rate.
    """)
    return


@app.cell
def _(
    Path,
    inventory_timeseries_df,
    os,
    output_dir_input,
    product_sales_summary_df,
):
    inv_out_dir = output_dir_input.value
    os.makedirs(inv_out_dir, exist_ok=True)

    inventory_timeseries_df.to_csv(Path(inv_out_dir) / "inventory_timeseries.csv", index=False)
    product_sales_summary_df.to_csv(Path(inv_out_dir) / "product_sales_summary.csv", index=False)
    return


if __name__ == "__main__":
    app.run()
