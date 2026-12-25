import pandas as pd

# Load the CSV file
df = pd.read_csv("messy_sales.csv")

# Display the first five rows
print("Original Dataset:")
print(df.head())

# Display dataset information
print("\nDataset Information:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())
print("\nDuplicate Rows:")
print(df[df.duplicated(keep=False)])
print("\nDuplicate Order IDs:")
print(df[df["Order_ID"].duplicated(keep=False)])
print("\nAll Order IDs:")
print(df["Order_ID"].tolist())

print("\nTotal Records:")
print(len(df))

print("\nMissing Values:")
print(df.isnull().sum())
# Handle missing values

# Fill missing quantity with median
df["Quantity"] = df["Quantity"].fillna(
    df["Quantity"].median()
)

# Check missing values again
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())
# Clean Customer Names
df["Customer_Name"] = df["Customer_Name"].str.strip().str.title()

# Clean City Names
df["City"] = df["City"].str.strip().str.title()

# Display cleaned columns
print("\nCleaned Customer Names:")
print(df["Customer_Name"])

print("\nCleaned City Names:")
print(df["City"])
# Convert Order_Date into datetime format
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Calculate Total Sales
df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

# Display results
print("\nUpdated Dataset:")
print(df[["Order_ID", "Customer_Name", "Product",
          "Quantity", "Unit_Price", "Total_Sales",
          "Order_Date"]])
# Export cleaned dataset
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned dataset saved successfully!")