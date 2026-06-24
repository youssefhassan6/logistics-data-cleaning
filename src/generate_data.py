import pandas as pd
import random
import numpy as np
from datetime import datetime, timedelta
import os

# --------- create folders if not exist ----------
os.makedirs("data/raw", exist_ok=True)

# --------- fake data ----------
cities = ["Alexandria", "Cairo", "Giza", "alex", "cairo ", "giza"]
status_list = ["Delivered", "delivrd", "DONE", "Shipped", "shipped", "returned"]

names = ["Ahmed", "Ali", "Omar", "Mohamed", None, "  ahmed", "ALI "]

def random_date():
    start = datetime(2024, 1, 1)
    end = datetime(2025, 1, 1)
    return start + timedelta(days=random.randint(0, 365))

data = []

for i in range(1, 6000):
    order_date = random_date()
    delivery_date = order_date + timedelta(days=random.randint(1, 10))

    data.append([
        i,
        random.choice(names),
        random.choice([
            "01012345678",
            "+20 1012345678",
            "010-123-456-78",
            None
        ]),
        random.choice(cities),
        order_date,
        delivery_date if random.random() > 0.1 else None,
        random.choice(status_list),
        random.choice([
            "1000", "1,000", "1000$", "EGP 1000", None
        ])
    ])

df = pd.DataFrame(data, columns=[
    "order_id", "customer_name", "phone", "city",
    "order_date", "delivery_date", "status", "price"
])

# --------- save raw data ----------
df.to_csv("data/raw/dirty_logistics.csv", index=False)

print("Done: dirty dataset created 🚚")