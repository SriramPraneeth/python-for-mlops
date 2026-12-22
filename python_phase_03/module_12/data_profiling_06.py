import pandas as pd

employees = {
    "name": [
        "Rahul", "Priya", None, "Sneha", "Vikram",
        "Anjali", "Kiran", "Rohan", "Rahul", None,
        "Amit", "Divya", "Arjun", "Neha", "Suresh",
        "Priya", "Kavya", "Ravi", "Anjali", "Meera"
    ],
    "department": [
        "IT", "HR", "Finance", None, "HR",
        "Finance", "IT", "Sales", "IT", "IT",
        None, "Sales", "IT", None, "Finance",
        "HR", "Sales", "IT", "Finance", None
    ],
    "salary": [
        75000, 60000, None, 90000, 55000,
        95000, None, 80000, 75000, 72000,
        65000, None, 85000, 78000, None,
        60000, 92000, None, 95000, 88000
    ],
    "age": [
        28, None, 30, 32, 26,
        35, 27, None, 28, 29,
        None, 31, 30, 27, 33,
        None, 34, 29, 35, None
    ],
    "experience": [
        4, 2, None, 8, 3,
        10, 4, 7, 4, None,
        5, 6, None, 3, 9,
        2, 8, None, 10, 6
    ],
    "city": [
        "Charlotte", "Dallas", None, "Chicago", "Atlanta",
        "New York", None, "Dallas", "Charlotte", "Chicago",
        "Boston", None, "Atlanta", "Dallas", None,
        "Dallas", "Chicago", None, "New York", "Boston"
    ]
}

def data_profiling(df: pd.DataFrame) -> dict:
    summary = {}
    numeric_columns = df.select_dtypes(include="number").columns

    categorical_columns = df.select_dtypes(
        include=["object", "string", "category"]
    ).columns

    for col in df.columns:
        summary[col] = {
            "dtype": str(df[col].dtype),
            "null_count": int(df[col].isna().sum()),
            "unique_count": df[col].nunique()
        }
        if col in numeric_columns:
            summary[col]["min"] = df[col].min()
            summary[col]["max"] = df[col].max()
        elif col in categorical_columns:
            summary[col]["most_frequent"] = df[col].mode().tolist()
    return summary


df = pd.DataFrame(employees)
result = data_profiling(df)

for column, details in result.items():
    print(f"column name: {column}")
    print(details)
    print("-------------------")