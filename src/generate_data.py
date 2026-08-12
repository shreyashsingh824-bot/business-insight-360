import numpy as np
import pandas as pd
from pathlib import Path

rng = np.random.default_rng(42)
out = Path(__file__).resolve().parents[1] / "data" / "generated"
out.mkdir(parents=True, exist_ok=True)

# Change this to 1_800_000 for a full-scale performance test.
N = 100_000

products = pd.DataFrame({
    "product_id": np.arange(1, 501),
    "product_name": [f"Product_{i}" for i in range(1, 501)],
    "category": rng.choice(["Electronics", "Accessories", "Appliances", "Computing"], 500)
})

customers = pd.DataFrame({
    "customer_id": np.arange(1, 10_001),
    "region": rng.choice(["North", "South", "East", "West"], 10_000),
    "segment": rng.choice(["Consumer", "Corporate", "Small Business"], 10_000)
})

sales = pd.DataFrame({
    "sale_id": np.arange(1, N + 1),
    "date": pd.date_range("2024-01-01", periods=N, freq="min"),
    "customer_id": rng.integers(1, 10_001, N),
    "product_id": rng.integers(1, 501, N),
    "quantity": rng.integers(1, 10, N),
    "unit_price": np.round(rng.uniform(10, 2500, N), 2),
    "discount": np.round(rng.uniform(0, 0.25, N), 3)
})

sales["gross_sales"] = sales["quantity"] * sales["unit_price"]
sales["net_sales"] = sales["gross_sales"] * (1 - sales["discount"])
sales["cost"] = sales["net_sales"] * rng.uniform(0.55, 0.85, N)
sales["gross_profit"] = sales["net_sales"] - sales["cost"]

products.to_csv(out / "dim_product.csv", index=False)
customers.to_csv(out / "dim_customer.csv", index=False)
sales.to_csv(out / "fact_sales.csv", index=False)

print(f"Generated {N:,} sales rows.")
print(f"To create 1.8M+ rows, change N to 1_800_000 and rerun.")
