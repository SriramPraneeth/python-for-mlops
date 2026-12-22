import pandas as pd

orders = {
    "order_id": [
        101, 102, 103, 104, 105,
        106, 107, 108, 109, 110,
        111, 112, 113, 114, 115
    ],
    "order_date": [
        "2024-01-15",
        "2024-02-29",
        "2024-03-31",
        "2024-04-20",
        "2024-06-15",
        "2024-08-10",
        "2024-12-25",
        "2025-01-01",
        "2025-05-18",
        "2025-09-30",
        "2025-11-22",
        "2026-01-03",
        "2026-04-15",
        "2026-07-19",
        "2026-12-31"
    ],
    "amount": [
        250, 500, 750, 300, 450,
        900, 1200, 650, 800, 350,
        950, 500, 750, 1200, 1500
    ]
}

def feature_engineering(df: pd.DataFrame, date_column: str) -> pd.DataFrame:
    df[date_column] =  pd.to_datetime(df[date_column])
    df['year'] = df[date_column].dt.year
    df['month'] = df[date_column].dt.month
    df['day_of_week'] = df[date_column].dt.dayofweek
    df['day_of_week_name'] = df[date_column].dt.day_name()
    df['is_weekend'] = df['day_of_week']>=5
    df['quarter'] = df[date_column].dt.quarter
    return df

df = pd.DataFrame(orders)

result = feature_engineering(df, "order_date")

print(result)
print(result.shape)