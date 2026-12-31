
from datetime import date
from dataclasses import dataclass
import json
import csv
from pathlib import Path
import numpy as np

from models.trip import Trip
from models.destination import Destination
from models.expense import Expense
from models.transport import Transport
from models.travel_category import TravelCategory


# ==========================================
# CO1 - TRIPWISE TRAVEL SYSTEM
# ==========================================

print("================================")
print("       TRIPWISE TRAVEL SYSTEM")
print("================================")

print("\nENTER TRIP DETAILS")

trip_id = int(input("Enter Trip ID: "))
city = input("Enter Destination City: ")

start_date = date.fromisoformat(
    input("Enter Start Date (YYYY-MM-DD): ")
)

end_date = date.fromisoformat(
    input("Enter End Date (YYYY-MM-DD): ")
)

transport_mode = input("Enter Transport Mode: ")
category_name = input("Enter Travel Category: ")

trip1 = Trip(
    trip_id, city, start_date, end_date,
    transport_mode, category_name
)

destination1 = Destination(
    1, city,
    input("Enter Country: "),
    input("Enter Destination Description: ")
)

transport1 = Transport(
    1, transport_mode,
    input("Enter Transport Provider: "),
    float(input("Enter Transport Cost: "))
)

category1 = TravelCategory(
    1, category_name,
    input("Enter Category Description: ")
)

print("\nENTER EXPENSE DETAILS")

expense1 = Expense(
    int(input("Enter Expense ID: ")),
    trip_id,
    input("Enter Expense Category: "),
    float(input("Enter Expense Amount: ")),
    date.fromisoformat(input("Enter Expense Date (YYYY-MM-DD): ")),
    input("Enter Expense Description: ")
)

print("\n===== TRIPWISE REPORT =====")

print("\nTRIP DETAILS")
print(trip1)

print("\nDESTINATION DETAILS")
print(destination1)

print("\nTRANSPORT DETAILS")
print(transport1)

print("\nTRAVEL CATEGORY")
print(category1)

print("\nEXPENSE DETAILS")
print(expense1)

print("\n===== MUTABILITY =====")

expense1.amount = 6000.0
print("Updated Expense:")
print(expense1)

print("\n===== IMMUTABILITY =====")

try:
    destination1.city = "Mumbai"
except Exception as e:
    print("Destination cannot be changed!")
    print("Error:", e)

print("\n===== CO1 COMPLETED =====")


# ==========================================
# CO2 - DATA MANAGEMENT
# ==========================================

print("\n===== CO2 IMPLEMENTATION =====")

DATA_FOLDER = Path("Data")
DATA_FOLDER.mkdir(exist_ok=True)

JSON_FILE = DATA_FOLDER / "trips.json"
CSV_FILE = DATA_FOLDER / "trips.csv"


@dataclass
class TripRecord:
    trip_id: int
    city: str
    start_date: str
    end_date: str
    transport_mode: str
    transport_cost: float
    expense_category: str
    expense_amount: float
    travel_category: str
    budget: float


# Sample Records
sample_records = [
    TripRecord(101, "Goa", "2026-12-10", "2026-12-15",
               "Flight", 1500, "Hotel", 6000, "Vacation", 10000),

    TripRecord(102, "Mumbai", "2026-12-18", "2026-12-21",
               "Train", 1200, "Food", 2000, "Business", 8000),

    TripRecord(103, "Delhi", "2026-12-25", "2026-12-28",
               "Bus", 800, "Shopping", 3000, "Personal", 7000)
]


def save_json(records):
    with open(JSON_FILE, "w") as file:
        json.dump(records, file, indent=4)


def load_json():
    try:
        if JSON_FILE.exists():
            with open(JSON_FILE, "r") as file:
                data = json.load(file)
                if isinstance(data, list):
                    return data
    except (OSError, json.JSONDecodeError) as e:
        print("JSON Error:", e)

    return []


def save_csv(records):
    if not records:
        return

    with open(CSV_FILE, "w", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=records[0].keys()
        )
        writer.writeheader()
        writer.writerows(records)


def load_csv():
    try:
        if CSV_FILE.exists():
            with open(CSV_FILE, "r", newline="") as file:
                return list(csv.DictReader(file))
    except (OSError, csv.Error) as e:
        print("CSV Error:", e)

    return []


# List, Dictionary, Set and Tuple

records = load_json()

if not records:
    records = [
        {
            "trip_id": r.trip_id,
            "city": r.city,
            "start_date": r.start_date,
            "end_date": r.end_date,
            "transport_mode": r.transport_mode,
            "transport_cost": r.transport_cost,
            "expense_category": r.expense_category,
            "expense_amount": r.expense_amount,
            "travel_category": r.travel_category,
            "budget": r.budget
        }
        for r in sample_records
    ]

    records.append({
        "trip_id": trip_id,
        "city": city,
        "start_date": str(start_date),
        "end_date": str(end_date),
        "transport_mode": transport_mode,
        "transport_cost": transport1.cost,
        "expense_category": expense1.category,
        "expense_amount": expense1.amount,
        "travel_category": category_name,
        "budget": 10000.0
    })

    save_json(records)
    save_csv(records)

trip_cities = [r["city"] for r in records]
trip_dictionary = {r["trip_id"]: r["city"] for r in records}
unique_cities = set(trip_cities)
trip_tuple = tuple(trip_cities)

print("\nList:", trip_cities)
print("Dictionary:", trip_dictionary)
print("Set:", unique_cities)
print("Tuple:", trip_tuple)


def get_positive_number(message):
    while True:
        try:
            value = float(input(message))
            if value <= 0:
                print("Enter a positive value!")
                continue
            return value
        except ValueError:
            print("Enter a valid number!")


def get_valid_date(message):
    while True:
        try:
            return date.fromisoformat(input(message))
        except ValueError:
            print("Invalid date! Use YYYY-MM-DD.")


def add_trip():
    print("\nENTER NEW TRIP DETAILS")

    try:
        new_id = int(input("Enter Trip ID: "))

        for record in records:
            if int(record["trip_id"]) == new_id:
                print("Trip ID already exists!")
                return

        new_city = input("Enter City: ").strip()

        if not new_city:
            print("City cannot be empty!")
            return

        new_start = get_valid_date("Enter Start Date (YYYY-MM-DD): ")
        new_end = get_valid_date("Enter End Date (YYYY-MM-DD): ")

        if new_end < new_start:
            print("End date cannot be before start date!")
            return

        new_transport = input("Enter Transport Mode: ").strip()
        transport_cost = get_positive_number("Enter Transport Cost: ")

        expense_category = input("Enter Expense Category: ").strip()
        expense_amount = get_positive_number("Enter Expense Amount: ")

        travel_category = input("Enter Travel Category: ").strip()
        budget = get_positive_number("Enter Trip Budget: ")

        new_record = {
            "trip_id": new_id,
            "city": new_city,
            "start_date": str(new_start),
            "end_date": str(new_end),
            "transport_mode": new_transport,
            "transport_cost": transport_cost,
            "expense_category": expense_category,
            "expense_amount": expense_amount,
            "travel_category": travel_category,
            "budget": budget
        }

        records.append(new_record)
        save_json(records)
        save_csv(records)

        print("New Trip Added Successfully!")

    except ValueError:
        print("Invalid Trip ID!")


def view_trips():
    print("\n===== ALL TRIP RECORDS =====")

    for record in records:
        print("\n--------------------")
        for key, value in record.items():
            print(key, ":", value)


def search_trip():
    try:
        search_id = int(input("Enter Trip ID to Search: "))

        for record in records:
            if int(record["trip_id"]) == search_id:
                print("\nTrip Found!")
                print(record)
                return

        print("Trip Not Found!")

    except ValueError:
        print("Enter a valid Trip ID!")


def update_trip():
    try:
        update_id = int(input("Enter Trip ID to Update: "))

        for record in records:
            if int(record["trip_id"]) == update_id:
                new_amount = get_positive_number(
                    "Enter Updated Expense Amount: "
                )

                record["expense_amount"] = new_amount

                save_json(records)
                save_csv(records)

                print("Trip Updated Successfully!")
                return

        print("Trip Not Found!")

    except ValueError:
        print("Invalid Trip ID!")


def calculate_trip_cost(record):
    return (
        float(record["transport_cost"])
        + float(record["expense_amount"])
    )


def show_analysis():
    if not records:
        print("No records available.")
        return

    total_cost = 0
    category_expenses = {}

    print("\n===== TRIPWISE ANALYSIS =====")

    for record in records:
        cost = calculate_trip_cost(record)
        total_cost += cost

        category = record["expense_category"]

        category_expenses[category] = (
            category_expenses.get(category, 0)
            + float(record["expense_amount"])
        )

        print(record["city"], "- Total Trip Cost:", cost)

    print("\nTotal Trip Cost:", total_cost)
    print("Average Trip Cost:", total_cost / len(records))

    print("\nCategory Wise Expenses:")
    for category, amount in category_expenses.items():
        print(category, ":", amount)

    print("\nBudget Variance:")
    for record in records:
        variance = float(record["budget"]) - calculate_trip_cost(record)
        print(record["city"], ":", variance)


def clean_records():
    global records

    cleaned = []
    seen_ids = set()

    for record in records:
        try:
            trip_key = int(record["trip_id"])

            if trip_key in seen_ids:
                continue

            if float(record["transport_cost"]) < 0:
                continue

            if float(record["expense_amount"]) < 0:
                continue

            seen_ids.add(trip_key)
            cleaned.append(record)

        except (ValueError, TypeError, KeyError):
            continue

    records = cleaned

    save_json(records)
    save_csv(records)

    print("Data Cleaning Completed!")
    print("Valid Records:", len(records))


# CO2 MENU

while True:

    print("\n================================")
    print("       TRIPWISE CO2 MENU")
    print("================================")

    print("1. Add New Trip")
    print("2. View All Trips")
    print("3. Search Trip")
    print("4. Update Trip")
    print("5. Show Trip Analysis")
    print("6. Clean Data")
    print("7. View JSON Data")
    print("8. View CSV Data")
    print("9. Exit CO2")

    choice = input("\nEnter Your Choice: ")

    if choice == "1":
        add_trip()

    elif choice == "2":
        view_trips()

    elif choice == "3":
        search_trip()

    elif choice == "4":
        update_trip()

    elif choice == "5":
        show_analysis()

    elif choice == "6":
        clean_records()

    elif choice == "7":
        print("\nJSON DATA:")
        print(load_json())

    elif choice == "8":
        print("\nCSV DATA:")
        print(load_csv())

    elif choice == "9":
        print("\nTRIPWISE CO2 COMPLETED!")
        break

    else:
        print("Invalid Choice! Try Again.")


# ==========================================
# CO3 - NUMPY DATA ANALYSIS
# ==========================================

print("\n================================")
print("       TRIPWISE CO3 - NUMPY")
print("================================")

if records:

    trip_ids = np.array([
        int(r["trip_id"]) for r in records
    ])

    transport_costs = np.array([
        float(r["transport_cost"]) for r in records
    ])

    expense_amounts = np.array([
        float(r["expense_amount"]) for r in records
    ])

    budgets = np.array([
        float(r["budget"]) for r in records
    ])

    print("\n===== NUMPY ARRAYS =====")
    print("Trip IDs:", trip_ids)
    print("Transport Costs:", transport_costs)
    print("Expense Amounts:", expense_amounts)
    print("Budgets:", budgets)

    print("\n===== ARRAY PROPERTIES =====")
    print("Shape:", trip_ids.shape)
    print("Data Type:", transport_costs.dtype)
    print("Number of Trips:", len(trip_ids))

    print("\n===== NUMPY STATISTICS =====")
    print("Total Expense:", np.sum(expense_amounts))
    print("Average Expense:", np.mean(expense_amounts))
    print("Maximum Expense:", np.max(expense_amounts))
    print("Minimum Expense:", np.min(expense_amounts))
    print("Standard Deviation:", np.std(expense_amounts))

    print("\n===== VECTORIZED OPERATIONS =====")

    total_trip_costs = transport_costs + expense_amounts

    print("Total Trip Costs:", total_trip_costs)

    print("\n===== BROADCASTING =====")

    updated_costs = total_trip_costs + 500
    print("Updated Costs:", updated_costs)

    print("\n===== BUDGET ANALYSIS =====")

    remaining_budget = budgets - total_trip_costs
    print("Remaining Budget:", remaining_budget)

    print("\n===== BOOLEAN FILTERING =====")

    expensive_trips = total_trip_costs > 5000
    print("Trips Above 5000:", expensive_trips)

    print("\n===== CO3 COMPLETED =====")

else:
    print("No trip records available!")

print("\n===== TRIPWISE PROJECT COMPLETED =====")
