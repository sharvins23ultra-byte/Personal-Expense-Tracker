from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from datetime import date

from database import create_database
from expense import Expense
from analysis import analyze_expenses

import sqlite3

app = FastAPI(title="Personal Expense Tracker")

create_database()


class ExpenseInput(BaseModel):
    amount: float = Field(gt=0)
    category: str
    description: str = ""
    date: date


@app.get("/")
def home():
    return {"message": "Welcome to Personal Expense Tracker"}


@app.post("/add-expense")
def add_expense(data: ExpenseInput):

    try:
        expense = Expense(
            data.amount,
            data.category,
            data.description,
            str(data.date)
        )

        expense.validate()

        connection = sqlite3.connect("expenses.db")
        cursor = connection.cursor()

        cursor.execute(
            """INSERT INTO expenses
            (amount, category, description, date)
            VALUES (?, ?, ?, ?)""",
            (
                expense.amount,
                expense.category,
                expense.description,
                expense.date
            )
        )

        connection.commit()
        connection.close()

        return {"message": "Expense added successfully"}

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except sqlite3.Error:
        raise HTTPException(status_code=500, detail="Database error")


@app.get("/expenses")
def get_expenses():

    try:
        connection = sqlite3.connect("expenses.db")
        connection.row_factory = sqlite3.Row

        cursor = connection.cursor()
        cursor.execute("SELECT * FROM expenses ORDER BY id DESC")

        expenses = [dict(row) for row in cursor.fetchall()]

        connection.close()

        return expenses

    except sqlite3.Error:
        raise HTTPException(status_code=500, detail="Database error")


@app.get("/analysis")
def get_analysis():

    result = analyze_expenses()

    if isinstance(result, dict) and "error" in result:
        raise HTTPException(status_code=500, detail=result["error"])

    return result