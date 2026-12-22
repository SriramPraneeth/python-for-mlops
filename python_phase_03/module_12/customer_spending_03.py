import pandas as pd

customers = pd.read_csv("customers.csv")
orders = pd.read_csv("orders.csv")

merged_data = pd.merge(customers, orders , on="customer_id", how ="inner")

total_spend=merged_data.groupby(["customer_id","name"])["order_amount"].sum()
total_spend = total_spend.reset_index()

total_spend = total_spend.rename(
    columns={"order_amount": "total_spend"}
)

top_customers = total_spend.sort_values(
    by=["total_spend", "customer_id"],
    ascending=[False, True]
).head(10)

print(top_customers)

top_customers.to_csv("top_10_customers.csv", index=False)