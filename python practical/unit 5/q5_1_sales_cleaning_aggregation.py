# Unit: 5
# Question Number: 5.1

import os

import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
pd.set_option("display.width", 140)
pd.set_option("display.max_columns", 20)


def build_raw_data():
    nan = np.nan
    rows = [
        (1001, "2026-01-05", "North", "Electronics", "Laptop", 3, 55000.0),
        (1002, "2026-01-07", "South", "Electronics", "Phone", 5, 21000.0),
        (1003, "2026-01-09", "East", "Furniture", "Chair", 10, 3500.0),
        (1004, "2026-01-12", "West", "Furniture", "Desk", 4, 8200.0),
        (1005, "2026-01-15", "North", "Grocery", "Rice Bag", nan, 1200.0),
        (1006, "2026-01-18", "South", "Grocery", "Cooking Oil", 25, nan),
        (1007, "2026-01-21", "East", "Electronics", "Headphones", 12, 2500.0),
        (1008, "2026-01-24", None, "Electronics", "Tablet", 6, 30000.0),
        (1009, "2026-01-27", "West", None, "Sofa", 2, 42000.0),
        (1010, "2026-02-02", "North", "Furniture", "Bookshelf", 7, 6400.0),
        (1011, "2026-02-05", "South", "Grocery", "Flour", 40, 450.0),
        (1012, "2026-02-08", "East", "Electronics", "Smartwatch", nan, 9500.0),
        (1013, "2026-02-11", "West", "Grocery", "Sugar", 30, 520.0),
        (1014, "2026-02-14", "North", "Electronics", "Camera", 2, 48000.0),
        (1015, "2026-02-17", "South", "Furniture", "Table", 3, nan),
        (1004, "2026-01-12", "West", "Furniture", "Desk", 4, 8200.0),
        (1011, "2026-02-05", "South", "Grocery", "Flour", 40, 450.0),
        (1016, "2026-02-20", "East", "Grocery", "Tea", 18, 800.0),
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    return pd.DataFrame(rows, columns=columns)


def section(title):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


def inspect(df):
    section("1. RAW DATA")
    print(df.to_string())
    print("\nShape:", df.shape)
    print("\nMissing values per column:")
    print(df.isna().sum())
    print("\nDuplicate rows:", int(df.duplicated().sum()))
    print(df[df.duplicated(keep=False)].sort_values("Order_ID").to_string())


def clean(df):
    section("2. CLEANING")
    before = len(df)
    df = df.drop_duplicates().reset_index(drop=True)
    print(f"Removed {before - len(df)} duplicate rows ({before} -> {len(df)})")

    df["Date"] = pd.to_datetime(df["Date"])
    for column in ("Units_Sold", "Unit_Price"):
        median = df[column].median()
        missing = int(df[column].isna().sum())
        df[column] = df[column].fillna(median)
        print(f"Imputed {missing} missing value(s) in {column} with median {median}")
    for column in ("Region", "Category"):
        mode = df[column].mode()[0]
        missing = int(df[column].isna().sum())
        df[column] = df[column].fillna(mode)
        print(f"Imputed {missing} missing value(s) in {column} with mode '{mode}'")

    df["Units_Sold"] = df["Units_Sold"].astype(int)
    print("\nMissing values after cleaning:", int(df.isna().sum().sum()))
    return df


def series_arithmetic(df):
    section("3. SERIES ARITHMETIC AND DATA ALIGNMENT")
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
    print(df[["Order_ID", "Product", "Units_Sold", "Unit_Price", "Total_Sales"]].head(8).to_string())

    price_series = pd.Series([100, 200, 300], index=["a", "b", "c"], name="price")
    units_series = pd.Series([2, 3, 4], index=["b", "c", "d"], name="units")
    aligned = price_series * units_series
    print("\nAlignment demo (indexes a,b,c  *  b,c,d):")
    print(aligned)
    print("\nWith fill_value=1 for missing labels:")
    print(price_series.mul(units_series, fill_value=1))

    tax = pd.Series(0.18, index=df.index)
    df["Total_With_GST"] = (df["Total_Sales"] * (1 + tax)).round(2)
    return df


def indexing_demo(df):
    section("4. INDEXING WITH loc AND iloc")
    print("First 3 rows, selected columns (iloc):")
    print(df.iloc[:3, [0, 4, 7]].to_string())
    print("\nOrders with Total_Sales > 100000 (loc boolean):")
    print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Region", "Product", "Total_Sales"]].to_string())
    print("\nElectronics sold in North or South (loc with isin):")
    mask = (df["Category"] == "Electronics") & (df["Region"].isin(["North", "South"]))
    print(df.loc[mask, ["Order_ID", "Region", "Product", "Units_Sold"]].to_string())
    print("\nLast 3 rows (iloc negative slice):")
    print(df.iloc[-3:, :5].to_string())
    indexed = df.set_index("Order_ID")
    print("\nLookup by label, order 1007:")
    print(indexed.loc[1007, ["Product", "Region", "Total_Sales"]].to_string())


def aggregation(df):
    section("5. GROUPED SUMMARIES")
    by_region = df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2)
    print("By Region:")
    print(by_region.sort_values("sum", ascending=False).to_string())

    by_category = df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2)
    print("\nBy Category:")
    print(by_category.sort_values("sum", ascending=False).to_string())

    combined = df.groupby(["Region", "Category"]).agg(
        Total_Sales=("Total_Sales", "sum"),
        Avg_Units=("Units_Sold", "mean"),
        Orders=("Order_ID", "count"),
    ).round(2)
    print("\nRegion x Category:")
    print(combined.to_string())

    pivot = df.pivot_table(index="Region", columns="Category", values="Total_Sales", aggfunc="sum", fill_value=0)
    print("\nPivot table (sales):")
    print(pivot.to_string())

    df["Month"] = df["Date"].dt.to_period("M").astype(str)
    monthly = df.groupby("Month")["Total_Sales"].sum()
    print("\nMonthly sales:")
    print(monthly.to_string())
    return by_region, by_category


def describe(df):
    section("6. DESCRIPTIVE STATISTICS")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2).to_string())
    best = df.loc[df["Total_Sales"].idxmax()]
    print(f"\nHighest sale: Order {best['Order_ID']} - {best['Product']} in {best['Region']} = {best['Total_Sales']:,.2f}")


def main():
    df = build_raw_data()
    inspect(df)
    df = clean(df)
    df = series_arithmetic(df)
    indexing_demo(df)
    aggregation(df)
    describe(df)
    output_path = os.path.join(BASE, "sales_cleaned.csv")
    df.to_csv(output_path, index=False)
    print(f"\nCleaned data saved to {os.path.basename(output_path)} ({len(df)} rows)")


if __name__ == "__main__":
    main()
