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

df = pd.DataFrame(employees)

print(df)


def clean_data(df):
    df= df.copy()
    numeric_columns = df.select_dtypes(include = "number").columns
    print(f"Numeric Columns are {numeric_columns}")

    for col in  numeric_columns:
        df[col] = df[col].fillna(df[col].median()) 

    string_columns = df.select_dtypes(include=["object", "string"]).columns

    print(f" String Columns are {string_columns}")
    for col in string_columns:
        df[col] = df[col].fillna("unknown")

    df= df.drop_duplicates()
    df = df.reset_index(drop= True)
    return df

cleaned_df = clean_data(df)

print("Original DataFrame:")
print(df)

print("Cleaned DataFrame:")
print(cleaned_df)

print("Missing values:")
print(cleaned_df.isna().sum())

print("Duplicate records:")
print(cleaned_df.duplicated().sum())