import pandas as pd
import os
import re


os.makedirs("data/cleaned", exist_ok=True)


df = pd.read_csv("data/raw/dirty_logistics.csv")

print("Raw data loaded:", df.shape)

# -------- 1. remove duplicates ----------
df = df.drop_duplicates(subset="order_id")

# -------- 2. clean customer names ----------
df["customer_name"] = df["customer_name"].astype(str).str.strip().str.title()
df["customer_name"] = df["customer_name"].replace("None", "Unknown")

# -------- 3. clean city ----------
df["city"] = df["city"].astype(str).str.strip().str.lower()

city_map = {
    "alex": "alexandria",
    "cairo ": "cairo",
    "giza": "giza"
}

df["city"] = df["city"].replace(city_map)

# -------- 4. clean phone ----------
def clean_phone(phone):
    phone = str(phone)
    phone = re.sub(r"\D", "", phone)  # remove non digits

    if phone.startswith("20"):
        phone = phone[2:]

    return phone

df["phone"] = df["phone"].apply(clean_phone)

# -------- 5. fix price ----------
df["price"] = df["price"].astype(str)
df["price"] = df["price"].str.replace(",", "")
df["price"] = df["price"].str.replace("$", "")
df["price"] = df["price"].str.replace("EGP", "")
df["price"] = pd.to_numeric(df["price"], errors="coerce")

# -------- 6. fix dates ----------
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df["delivery_date"] = pd.to_datetime(df["delivery_date"], errors="coerce")

# -------- 7. clean status ----------
df["status"] = df["status"].astype(str).str.lower().str.strip()

status_map = {
    "delivered": "delivered",
    "delivrd": "delivered",
    "done": "delivered",
    "shipped": "shipped",
    "returned": "returned"
}

df["status"] = df["status"].replace(status_map)

# -------- 8. handle missing values ----------
df["customer_name"] = df["customer_name"].replace("nan", "Unknown")
df["delivery_date"] = df["delivery_date"].fillna(df["order_date"])

df["price"] = df["price"].fillna(df["price"].median())

# -------- 9. feature engineering ----------
df["delivery_time_days"] = (df["delivery_date"] - df["order_date"]).dt.days

# -------- save cleaned ----------
output_path = "data/cleaned/clean_logistics.csv"
df.to_csv(output_path, index=False)

print("Done: cleaned dataset saved ✅")
print("Final shape:", df.shape)