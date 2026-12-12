import sqlite3
import pandas as pd


def analyze_expenses():

    try:
        connection = sqlite3.connect("expenses.db")

        query = "SELECT * FROM expenses"

        df = pd.read_sql_query(query, connection)

        connection.close()

        if df.empty:
            return "No expenses available for analysis."

        total = df["amount"].sum()

        category_summary = (
            df.groupby("category")["amount"]
            .sum()
            .to_dict()
        )

        return {
            "total_expenses": round(float(total), 2),
            "category_summary": category_summary
        }

    except (sqlite3.Error, pd.errors.DatabaseError) as error:
        return {"error": str(error)}