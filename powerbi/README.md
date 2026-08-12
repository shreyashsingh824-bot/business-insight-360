# Power BI Build Guide

1. Import `dim_product`, `dim_customer` and `fact_sales`.
2. Create a Date table.
3. Relate:
   - DimCustomer[customer_id] -> FactSales[customer_id]
   - DimProduct[product_id] -> FactSales[product_id]
4. Create the measures in `DAX_Measures.txt`.
5. Build pages:
   - Executive Overview
   - Finance
   - Sales
   - Marketing
   - Supply Chain
6. Add slicers for Date, Region, Segment and Category.
