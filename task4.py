import pandas as pd
import matplotlib.pyplot as plt

# Sample dataset
data = {
    "OrderID": [101, 102, 103, 103, 104],
    "Customer": ["Ram", "Sita", "Ram", "Ram", "John"],
    "Sales": [5000, None, 5000, 5000, 7000],
    "Quantity": [2, 1, 2, 2, None],
    "City": ["Hyderabad", "Vizag", "Hyderabad", "Hyderabad", "Chennai"]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df["Sales"] = df["Sales"].fillna(df["Sales"].mean())
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

# Report
print("\n===== REPORT =====")
print("Total Records:", len(df))
print("Total Sales:", df["Sales"].sum())
print("Average Sales:", df["Sales"].mean())

# Excel Report
summary = pd.DataFrame({
    "Metric": ["Total Records", "Total Sales", "Average Sales"],
    "Value": [len(df), df["Sales"].sum(), df["Sales"].mean()]
})

summary.to_excel("report.xlsx", index=False)

# Chart
city_sales = df.groupby("City")["Sales"].sum()

plt.figure(figsize=(6,4))
city_sales.plot(kind="bar")
plt.title("Sales by City")
plt.tight_layout()
plt.savefig("sales_chart.png")
plt.show()

print("\nProject Completed Successfully!")