
import pandas as pd
import os


def analyze_data(file_path):

    # Step 1: Read CSV or Excel file
    file_extension = os.path.splitext(file_path)[1].lower()

    if file_extension == ".csv":
        df = pd.read_csv(file_path)

    elif file_extension == ".xlsx":
        df = pd.read_excel(file_path, engine="openpyxl")

    else:
        raise ValueError("Only CSV and Excel (.xlsx) files are supported.")

    # Step 2: Check whether the file is empty
    if df.empty:
        raise ValueError("The uploaded file is empty.")

    # Step 3: Check required columns
    required_columns = ["Product", "Sales", "Expenses"]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing required column: {column}")

    # Step 4: Convert Sales and Expenses into numeric values
    for column in ["Sales", "Expenses"]:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # Step 5: Check invalid or missing numbers
    if df[["Sales", "Expenses"]].isnull().any().any():
        raise ValueError("Sales and Expenses must contain valid numbers.")

    # Step 6: Check negative numbers
    if (df[["Sales", "Expenses"]] < 0).any().any():
        raise ValueError("Sales and Expenses cannot be negative.")

    # Step 7: Remove duplicate records
    duplicate_count = int(df.duplicated().sum())
    df = df.drop_duplicates()

    # Step 8: Calculate total sales and expenses
    total_sales = int(df["Sales"].sum())
    total_expenses = int(df["Expenses"].sum())

    if total_sales == 0:
        raise ValueError("Total sales cannot be zero.")

    total_profit = total_sales - total_expenses

    # Step 9: Calculate average sales and expenses
    average_sales = round(float(df["Sales"].mean()), 2)
    average_expenses = round(float(df["Expenses"].mean()), 2)

    # Step 10: Calculate product-wise profit
    df["Profit"] = df["Sales"] - df["Expenses"]

    # Step 11: Sort products by profit
    df = df.sort_values(by="Profit", ascending=False)

    # Step 12: Calculate product-wise profit margin
    df["Profit_Margin"] = (
        (df["Profit"] / df["Sales"]) * 100
    ).round(2)

    # Step 13: Find best and worst products
    best_product = df.loc[df["Profit"].idxmax(), "Product"]
    worst_product = df.loc[df["Profit"].idxmin(), "Product"]

    highest_sales_product = df.loc[df["Sales"].idxmax(), "Product"]
    lowest_sales_product = df.loc[df["Sales"].idxmin(), "Product"]

    # Step 14: Calculate overall profit margin
    profit_margin = round(
        (total_profit / total_sales) * 100, 2
    )

    df["Sales_Contribution"] = (
        (df["Sales"] / total_sales) * 100
    ).round(2)

    expense_percentage = round(
        (total_expenses / total_sales) * 100, 2
    )

    # Step 15: Classify business performance
    if profit_margin >= 40:
        performance_status = "Excellent"
    elif profit_margin >= 20:
        performance_status = "Good"
    elif profit_margin >= 10:
        performance_status = "Average"
    else:
        performance_status = "Needs Improvement"

    # Step 16: Generate business insights
    insights = []

    if profit_margin >= 40:
        insights.append("Your business has an excellent profit margin.")

    if expense_percentage > 60:
        insights.append("Your expenses are high compared to sales.")

    if best_product:
        insights.append(
            f"{best_product} is your most profitable product."
        )

    if worst_product:
        insights.append(
            f"{worst_product} is your least profitable product."
        )

    # Step 17: Identify low-profit products
    low_profit_products = df.loc[
        df["Profit_Margin"] < 20, "Product"
    ].tolist()

    # Step 18: Generate overall business summary
    business_summary = {
        "total_products": int(len(df)),
        "total_sales": total_sales,
        "total_expenses": total_expenses,
        "total_profit": total_profit,
        "profit_margin": profit_margin,
        "performance_status": performance_status
    }

    # Step 19: Prepare final result
    result = {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "total_sales": total_sales,
        "total_expenses": total_expenses,
        "total_profit": total_profit,
        "most_profitable_product": best_product,
        "least_profitable_product": worst_product,
        "highest_sales_product": highest_sales_product,
        "lowest_sales_product": lowest_sales_product,
        "profit_margin": profit_margin,
        "expense_percentage": expense_percentage,
        "performance_status": performance_status,
        "duplicate_records_removed": duplicate_count,
        "average_sales": average_sales,
        "average_expenses": average_expenses,
        "business_insights": insights,
        "business_summary": business_summary,
        "low_profit_products": low_profit_products,
        "product_performance": df.to_dict(orient="records")
    }

    return result
