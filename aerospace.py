import pandas as pd

parts = pd.read_csv("parts_master.csv")
purchase_orders = pd.read_csv("purchase_orders.csv")
quality_incidents = pd.read_csv("quality_incidents.csv")
supply_chain_history = pd.read_csv("supply_chain_history.csv")

print("PARTS MASTER")
print(parts.head())

print("\nPURCHASE ORDERS")
print(purchase_orders.head())

print("\nQUALITY INCIDENTS")
print(quality_incidents.head())

print("\nSUPPLY CHAIN HISTORY")
print(supply_chain_history.head())

# Dataset Size Check
# Verifies the number of rows and columns in each dataset.

print("\n--- DATASET SIZES ---")
print("Parts Master:", parts.shape)
print("Purchase Orders:", purchase_orders.shape)
print("Quality Incidents:", quality_incidents.shape)
print("Supply Chain History:", supply_chain_history.shape)


# Column Name Check
# Confirms that all expected columns are present and correctly named.

print("\n--- COLUMN NAMES ---")
print("Parts Master:")
print(parts.columns.tolist())

print("\nPurchase Orders:")
print(purchase_orders.columns.tolist())

print("\nQuality Incidents:")
print(quality_incidents.columns.tolist())

print("\nSupply Chain History:")
print(supply_chain_history.columns.tolist())


# Data Type Check
# Reviews whether each column has the appropriate data type, such as integer, float, string, boolean, or datetime.

print("\n--- DATA TYPES ---")
print("\nParts Master:")
print(parts.dtypes)

print("\nPurchase Orders:")
print(purchase_orders.dtypes)

print("\nQuality Incidents:")
print(quality_incidents.dtypes)

print("\nSupply Chain History:")
print(supply_chain_history.dtypes)


# Date Conversion Check
# Converts date columns from string format to datetime format for time-based analysis.

supply_chain_history["date"] = pd.to_datetime(
    supply_chain_history["date"],
    errors="coerce"
)

purchase_orders["order_date"] = pd.to_datetime(
    purchase_orders["order_date"],
    errors="coerce"
)

purchase_orders["promised_date"] = pd.to_datetime(
    purchase_orders["promised_date"],
    errors="coerce"
)

purchase_orders["receipt_date"] = pd.to_datetime(
    purchase_orders["receipt_date"],
    errors="coerce"
)

quality_incidents["incident_date"] = pd.to_datetime(
    quality_incidents["incident_date"],
    errors="coerce"
)

print("\nDate columns were converted to datetime format.")


# Missing Value Check
# Identifies null or missing values in each column.

print("\n--- MISSING VALUES ---")

print("\nParts Master:")
print(parts.isnull().sum())

print("\nPurchase Orders:")
print(purchase_orders.isnull().sum())

print("\nQuality Incidents:")
print(quality_incidents.isnull().sum())

print("\nSupply Chain History:")
print(supply_chain_history.isnull().sum())


# Duplicate Row Check
# Detects fully duplicated rows in each dataset.

print("\n--- FULLY DUPLICATED ROWS ---")
print("Parts Master:", parts.duplicated().sum())
print("Purchase Orders:", purchase_orders.duplicated().sum())
print("Quality Incidents:", quality_incidents.duplicated().sum())
print("Supply Chain History:", supply_chain_history.duplicated().sum())


# Unique Identifier Check
# Verifies that primary identifiers such as part_id, po_id, and incident_id are unique.

print("\n--- DUPLICATED IDENTIFIERS ---")

print(
    "Duplicated part_id in Parts Master:",
    parts["part_id"].duplicated().sum()
)

print(
    "Duplicated po_id in Purchase Orders:",
    purchase_orders["po_id"].duplicated().sum()
)

print(
    "Duplicated incident_id in Quality Incidents:",
    quality_incidents["incident_id"].duplicated().sum()
)

history_key_duplicates = supply_chain_history.duplicated(
    subset=["date", "site_id", "part_id"]
).sum()

print(
    "Duplicated date-site-part combinations:",
    history_key_duplicates
)


# Negative Value Check
# Identifies invalid negative values in quantity, cost, inventory, lead time, and scrap-related columns.

print("\n--- NEGATIVE VALUE CHECKS ---")

parts_numeric_columns = [
    "unit_cost",
    "lead_time_days",
    "shelf_life_days"
]

purchase_order_numeric_columns = [
    "ordered_qty",
    "received_qty"
]

quality_numeric_columns = [
    "scrap_qty"
]

history_numeric_columns = [
    "consumption_qty",
    "on_hand_qty",
    "backorder_qty",
    "blocked_qty",
    "forecast_qty"
]

for column in parts_numeric_columns:
    print(
        f"Negative {column} in Parts Master:",
        (parts[column] < 0).sum()
    )

for column in purchase_order_numeric_columns:
    print(
        f"Negative {column} in Purchase Orders:",
        (purchase_orders[column] < 0).sum()
    )

for column in quality_numeric_columns:
    print(
        f"Negative {column} in Quality Incidents:",
        (quality_incidents[column] < 0).sum()
    )

for column in history_numeric_columns:
    print(
        f"Negative {column} in Supply Chain History:",
        (supply_chain_history[column] < 0).sum()
    )


# Date Logic Check
# Verifies that promised and receipt dates are not earlier than the order date.

print("\n--- DATE LOGIC CHECKS ---")

promised_before_order = (
    purchase_orders["promised_date"]
    < purchase_orders["order_date"]
).sum()

receipt_before_order = (
    purchase_orders["receipt_date"]
    < purchase_orders["order_date"]
).sum()

print(
    "Promised date earlier than order date:",
    promised_before_order
)

print(
    "Receipt date earlier than order date:",
    receipt_before_order
)


# Purchase Order Quantity Check
# Checks for zero quantities and cases where received quantity exceeds ordered quantity.

print("\n--- PURCHASE ORDER QUANTITY CHECKS ---")

print(
    "Orders with received quantity greater than ordered quantity:",
    (
        purchase_orders["received_qty"]
        > purchase_orders["ordered_qty"]
    ).sum()
)

print(
    "Orders with zero ordered quantity:",
    (purchase_orders["ordered_qty"] == 0).sum()
)

print(
    "Orders with zero received quantity:",
    (purchase_orders["received_qty"] == 0).sum()
)


# Inventory Logic Check
# Verifies that blocked inventory does not exceed on-hand inventory and that available inventory is not negative.

print("\n--- INVENTORY LOGIC CHECKS ---")

print(
    "Rows where blocked stock is greater than on-hand stock:",
    (
        supply_chain_history["blocked_qty"]
        > supply_chain_history["on_hand_qty"]
    ).sum()
)

supply_chain_history["available_qty"] = (
    supply_chain_history["on_hand_qty"]
    - supply_chain_history["blocked_qty"]
)

print(
    "Rows with negative available quantity:",
    (supply_chain_history["available_qty"] < 0).sum()
)


# Referential Integrity Check
# Confirms that every part_id used in operational datasets exists in the parts master table.

print("\n--- PART ID REFERENTIAL INTEGRITY ---")

master_part_ids = set(parts["part_id"])

history_unknown_parts = (
    ~supply_chain_history["part_id"].isin(master_part_ids)
).sum()

purchase_order_unknown_parts = (
    ~purchase_orders["part_id"].isin(master_part_ids)
).sum()

quality_unknown_parts = (
    ~quality_incidents["part_id"].isin(master_part_ids)
).sum()

print(
    "Unknown part_id values in Supply Chain History:",
    history_unknown_parts
)

print(
    "Unknown part_id values in Purchase Orders:",
    purchase_order_unknown_parts
)

print(
    "Unknown part_id values in Quality Incidents:",
    quality_unknown_parts
)


# Categorical Value Check
# Reviews the unique categories and their frequencies in fields such as criticality class, supplier risk class, defect severity, and forecast type.

print("\n--- CATEGORICAL VALUES ---")

print(
    "\nCriticality classes:",
    parts["criticality_class"].value_counts(dropna=False)
)

print(
    "\nSupplier risk classes:",
    parts["supplier_risk_class"].value_counts(dropna=False)
)

print(
    "\nRepairable values:",
    parts["is_repairable"].value_counts(dropna=False)
)

print(
    "\nPlanned maintenance values:",
    supply_chain_history["planned_maintenance"].value_counts(
        dropna=False
    )
)

print(
    "\nForecast types:",
    supply_chain_history["forecast_type"].value_counts(
        dropna=False
    )
)

print(
    "\nDefect severities:",
    quality_incidents["defect_severity"].value_counts(
        dropna=False
    )
)

print(
    "\nDefect types:",
    quality_incidents["defect_type"].value_counts(
        dropna=False
    )
)


# Date Range Check
# Identifies the minimum and maximum dates covered by each dataset.

print("\n--- DATE RANGES ---")

print(
    "Supply Chain History:",
    supply_chain_history["date"].min(),
    "-",
    supply_chain_history["date"].max()
)

print(
    "Purchase Order Dates:",
    purchase_orders["order_date"].min(),
    "-",
    purchase_orders["order_date"].max()
)

print(
    "Receipt Dates:",
    purchase_orders["receipt_date"].min(),
    "-",
    purchase_orders["receipt_date"].max()
)

print(
    "Quality Incident Dates:",
    quality_incidents["incident_date"].min(),
    "-",
    quality_incidents["incident_date"].max()
)



# KPI 1: PART AVAILABILITY RATE

# Calculate usable inventory after excluding blocked stock
supply_chain_history["available_qty"] = (
    supply_chain_history["on_hand_qty"]
    - supply_chain_history["blocked_qty"]
)

# Calculate total demand including current consumption and backorders
supply_chain_history["demand_qty"] = (
    supply_chain_history["consumption_qty"]
    + supply_chain_history["backorder_qty"]
)

# Keep only observations where demand exists
demand_observations = supply_chain_history[
    supply_chain_history["demand_qty"] > 0
].copy()

# Mark whether usable inventory is available
demand_observations["is_available"] = (
    demand_observations["available_qty"] > 0
)

# Calculate the overall Part Availability Rate
part_availability_rate = (
    demand_observations["is_available"].mean() * 100
)

# Calculate supporting observation counts
available_observations = (
    demand_observations["is_available"].sum()
)

unavailable_observations = (
    (~demand_observations["is_available"]).sum()
)

# The results
print("\n--- PART AVAILABILITY RATE ---")
print("Total demand observations:", len(demand_observations))
print("Available observations:", available_observations)
print("Unavailable observations:", unavailable_observations)
print(f"Part Availability Rate: {part_availability_rate:.2f}%")


# KPI 2: BACKORDER RATE

# Calculate total demand if the column has not been created yet
supply_chain_history["demand_qty"] = (
    supply_chain_history["consumption_qty"]
    + supply_chain_history["backorder_qty"]
)

# Keep only observations where demand exists
demand_observations = supply_chain_history[
    supply_chain_history["demand_qty"] > 0
].copy()

# Calculate total demand and total backorder quantities
total_demand_qty = demand_observations["demand_qty"].sum()
total_backorder_qty = demand_observations["backorder_qty"].sum()

# Calculate the quantity-based Backorder Rate
backorder_rate = (
    total_backorder_qty / total_demand_qty
) * 100

# Calculate the number of observations with backorders
backorder_observations = (
    demand_observations["backorder_qty"] > 0
).sum()

# The results
print("\n--- BACKORDER RATE ---")
print("Total demand quantity:", total_demand_qty)
print("Total backorder quantity:", total_backorder_qty)
print("Observations with backorders:", backorder_observations)
print(f"Backorder Rate: {backorder_rate:.2f}%")


# KPI 3: SERVICE LEVEL BY CRITICALITY


# Add criticality class information to the supply chain history
history_with_criticality = supply_chain_history.merge(
    parts[["part_id", "criticality_class"]],
    on="part_id",
    how="left"
)

# Calculate total demand for each observation
history_with_criticality["demand_qty"] = (
    history_with_criticality["consumption_qty"]
    + history_with_criticality["backorder_qty"]
)

# Keep only observations where demand exists
criticality_demand = history_with_criticality[
    history_with_criticality["demand_qty"] > 0
].copy()

# Aggregate consumption, backorders, and demand by criticality class
service_level_by_criticality = (
    criticality_demand
    .groupby("criticality_class")
    .agg(
        total_consumption_qty=("consumption_qty", "sum"),
        total_backorder_qty=("backorder_qty", "sum"),
        total_demand_qty=("demand_qty", "sum")
    )
    .reset_index()
)

# Calculate the quantity-based service level
service_level_by_criticality["service_level_pct"] = (
    service_level_by_criticality["total_consumption_qty"]
    / service_level_by_criticality["total_demand_qty"]
) * 100

# Arrange criticality classes in logical order
criticality_order = ["A", "B", "C"]

service_level_by_criticality["criticality_class"] = pd.Categorical(
    service_level_by_criticality["criticality_class"],
    categories=criticality_order,
    ordered=True
)

service_level_by_criticality = (
    service_level_by_criticality
    .sort_values("criticality_class")
)

# The results
print("\n--- SERVICE LEVEL BY CRITICALITY ---")
print(service_level_by_criticality.to_string(index=False))


# KPI 4: INVENTORY VALUE

# Add unit cost information to the supply chain history
history_with_cost = supply_chain_history.merge(
    parts[["part_id", "unit_cost", "criticality_class"]],
    on="part_id",
    how="left"
)

# Calculate inventory value for each site-part-week observation
history_with_cost["inventory_value"] = (
    history_with_cost["on_hand_qty"]
    * history_with_cost["unit_cost"]
)

# Calculate total inventory value for each week
weekly_inventory_value = (
    history_with_cost
    .groupby("date", as_index=False)
    .agg(
        total_inventory_value=("inventory_value", "sum")
    )
    .sort_values("date")
)

# Calculate the average weekly inventory value
average_weekly_inventory_value = (
    weekly_inventory_value["total_inventory_value"].mean()
)

# Identify the latest inventory snapshot
latest_inventory_date = weekly_inventory_value["date"].max()

latest_inventory_value = weekly_inventory_value.loc[
    weekly_inventory_value["date"] == latest_inventory_date,
    "total_inventory_value"
].iloc[0]

# Calculate inventory value by criticality class for the latest week
latest_inventory_by_criticality = (
    history_with_cost[
        history_with_cost["date"] == latest_inventory_date
    ]
    .groupby("criticality_class", as_index=False)
    .agg(
        inventory_value=("inventory_value", "sum")
    )
)

# Arrange criticality classes in logical order
criticality_order = ["A", "B", "C"]

latest_inventory_by_criticality["criticality_class"] = pd.Categorical(
    latest_inventory_by_criticality["criticality_class"],
    categories=criticality_order,
    ordered=True
)

latest_inventory_by_criticality = (
    latest_inventory_by_criticality
    .sort_values("criticality_class")
)

# The results
print("\n--- INVENTORY VALUE ---")
print(f"Average Weekly Inventory Value: {average_weekly_inventory_value:,.2f}")
print(f"Latest Inventory Date: {latest_inventory_date.date()}")
print(f"Latest Inventory Value: {latest_inventory_value:,.2f}")

print("\n--- LATEST INVENTORY VALUE BY CRITICALITY ---")
print(latest_inventory_by_criticality.to_string(index=False))


# KPI 5: BLOCKED STOCK PERCENTAGE

# Calculate total on-hand and blocked quantities for each week
weekly_blocked_stock = (
    supply_chain_history
    .groupby("date", as_index=False)
    .agg(
        total_on_hand_qty=("on_hand_qty", "sum"),
        total_blocked_qty=("blocked_qty", "sum")
    )
    .sort_values("date")
)

# Keep only weeks with positive on-hand inventory
weekly_blocked_stock = weekly_blocked_stock[
    weekly_blocked_stock["total_on_hand_qty"] > 0
].copy()

# Calculate the blocked stock percentage for each week
weekly_blocked_stock["blocked_stock_pct"] = (
    weekly_blocked_stock["total_blocked_qty"]
    / weekly_blocked_stock["total_on_hand_qty"]
) * 100

# Calculate the average weekly blocked stock percentage
average_blocked_stock_pct = (
    weekly_blocked_stock["blocked_stock_pct"].mean()
)

# Identify the latest inventory snapshot
latest_blocked_date = weekly_blocked_stock["date"].max()

latest_blocked_stock = weekly_blocked_stock[
    weekly_blocked_stock["date"] == latest_blocked_date
].iloc[0]

# Add criticality class information
history_with_criticality = supply_chain_history.merge(
    parts[["part_id", "criticality_class"]],
    on="part_id",
    how="left"
)

# Select the latest inventory snapshot
latest_history = history_with_criticality[
    history_with_criticality["date"] == latest_blocked_date
].copy()

# Aggregate stock quantities by criticality class
blocked_stock_by_criticality = (
    latest_history
    .groupby("criticality_class", as_index=False)
    .agg(
        total_on_hand_qty=("on_hand_qty", "sum"),
        total_blocked_qty=("blocked_qty", "sum")
    )
)

# Calculate blocked stock percentage by criticality class
blocked_stock_by_criticality["blocked_stock_pct"] = (
    blocked_stock_by_criticality["total_blocked_qty"]
    / blocked_stock_by_criticality["total_on_hand_qty"]
) * 100

# Arrange criticality classes in logical order
criticality_order = ["A", "B", "C"]

blocked_stock_by_criticality["criticality_class"] = pd.Categorical(
    blocked_stock_by_criticality["criticality_class"],
    categories=criticality_order,
    ordered=True
)

blocked_stock_by_criticality = (
    blocked_stock_by_criticality
    .sort_values("criticality_class")
)

# the results
print("\n--- BLOCKED STOCK PERCENTAGE ---")
print(f"Average Weekly Blocked Stock Percentage: {average_blocked_stock_pct:.2f}%")
print(f"Latest Inventory Date: {latest_blocked_date.date()}")
print(f"Latest On-Hand Quantity: {latest_blocked_stock['total_on_hand_qty']:,.0f}")
print(f"Latest Blocked Quantity: {latest_blocked_stock['total_blocked_qty']:,.0f}")
print(f"Latest Blocked Stock Percentage: {latest_blocked_stock['blocked_stock_pct']:.2f}%")

print("\n--- LATEST BLOCKED STOCK BY CRITICALITY ---")
print(blocked_stock_by_criticality.to_string(index=False))


# KPI 6: OTIF


# Determine whether each purchase order was delivered on time
purchase_orders["is_on_time"] = (
    purchase_orders["receipt_date"]
    <= purchase_orders["promised_date"]
)

# Determine whether each purchase order was delivered in full
purchase_orders["is_in_full"] = (
    purchase_orders["received_qty"]
    >= purchase_orders["ordered_qty"]
)

# Mark orders that meet both OTIF conditions
purchase_orders["is_otif"] = (
    purchase_orders["is_on_time"]
    & purchase_orders["is_in_full"]
)

# Calculate overall OTIF performance
total_orders = len(purchase_orders)

on_time_orders = purchase_orders["is_on_time"].sum()
in_full_orders = purchase_orders["is_in_full"].sum()
otif_orders = purchase_orders["is_otif"].sum()

on_time_rate = (
    on_time_orders / total_orders
) * 100

in_full_rate = (
    in_full_orders / total_orders
) * 100

otif_rate = (
    otif_orders / total_orders
) * 100

# Calculate OTIF performance by supplier
otif_by_supplier = (
    purchase_orders
    .groupby("supplier_id")
    .agg(
        total_orders=("po_id", "count"),
        on_time_orders=("is_on_time", "sum"),
        in_full_orders=("is_in_full", "sum"),
        otif_orders=("is_otif", "sum")
    )
    .reset_index()
)

# Calculate supplier-level OTIF percentages
otif_by_supplier["on_time_rate_pct"] = (
    otif_by_supplier["on_time_orders"]
    / otif_by_supplier["total_orders"]
) * 100

otif_by_supplier["in_full_rate_pct"] = (
    otif_by_supplier["in_full_orders"]
    / otif_by_supplier["total_orders"]
) * 100

otif_by_supplier["otif_rate_pct"] = (
    otif_by_supplier["otif_orders"]
    / otif_by_supplier["total_orders"]
) * 100

# Sort suppliers from lowest to highest OTIF performance
otif_by_supplier = otif_by_supplier.sort_values(
    "otif_rate_pct"
)

# Display the overall results
print("\n--- OTIF ---")
print("Total Orders:", total_orders)
print("On-Time Orders:", on_time_orders)
print("In-Full Orders:", in_full_orders)
print("OTIF Orders:", otif_orders)
print(f"On-Time Rate: {on_time_rate:.2f}%")
print(f"In-Full Rate: {in_full_rate:.2f}%")
print(f"Overall OTIF Rate: {otif_rate:.2f}%")

# Display suppliers with the lowest OTIF performance
print("\n--- SUPPLIERS WITH LOWEST OTIF RATES ---")
print(
    otif_by_supplier.head(10).to_string(index=False)
)


# KPI 7: LEAD TIME VARIABILITY


# Calculate actual lead time in days for each purchase order
purchase_orders["actual_lead_time_days"] = (
    purchase_orders["receipt_date"]
    - purchase_orders["order_date"]
).dt.days

# Calculate overall lead time statistics
overall_average_lead_time = (
    purchase_orders["actual_lead_time_days"].mean()
)

overall_median_lead_time = (
    purchase_orders["actual_lead_time_days"].median()
)

overall_lead_time_variability = (
    purchase_orders["actual_lead_time_days"].std()
)

overall_min_lead_time = (
    purchase_orders["actual_lead_time_days"].min()
)

overall_max_lead_time = (
    purchase_orders["actual_lead_time_days"].max()
)

overall_lead_time_cv = (
    overall_lead_time_variability
    / overall_average_lead_time
) * 100

# Calculate lead time statistics by supplier
lead_time_by_supplier = (
    purchase_orders
    .groupby("supplier_id")
    .agg(
        total_orders=("po_id", "count"),
        average_lead_time_days=("actual_lead_time_days", "mean"),
        lead_time_std_days=("actual_lead_time_days", "std"),
        minimum_lead_time_days=("actual_lead_time_days", "min"),
        maximum_lead_time_days=("actual_lead_time_days", "max")
    )
    .reset_index()
)

# Calculate the coefficient of variation by supplier
lead_time_by_supplier["lead_time_cv_pct"] = (
    lead_time_by_supplier["lead_time_std_days"]
    / lead_time_by_supplier["average_lead_time_days"]
) * 100

# Sort suppliers from highest to lowest lead time variability
lead_time_by_supplier = lead_time_by_supplier.sort_values(
    "lead_time_std_days",
    ascending=False
)

# Display overall results
print("\n--- LEAD TIME VARIABILITY ---")
print(f"Average Lead Time: {overall_average_lead_time:.2f} days")
print(f"Median Lead Time: {overall_median_lead_time:.2f} days")
print(f"Lead Time Standard Deviation: {overall_lead_time_variability:.2f} days")
print(f"Minimum Lead Time: {overall_min_lead_time} days")
print(f"Maximum Lead Time: {overall_max_lead_time} days")
print(f"Lead Time Coefficient of Variation: {overall_lead_time_cv:.2f}%")

# Display suppliers with the highest lead time variability
print("\n--- SUPPLIERS WITH HIGHEST LEAD TIME VARIABILITY ---")
print(
    lead_time_by_supplier.head(10).to_string(index=False)
)


# KPI 8: QUALITY INCIDENT RATE

# Calculate overall purchase order and quality incident totals
total_purchase_orders = len(purchase_orders)
total_quality_incidents = len(quality_incidents)
total_received_qty = purchase_orders["received_qty"].sum()
total_scrap_qty = quality_incidents["scrap_qty"].sum()

# Calculate quality incidents per 100 purchase orders
quality_incident_rate = (
    total_quality_incidents
    / total_purchase_orders
) * 100

# Calculate scrap quantity per 1,000 received units
scrap_rate_per_1000_units = (
    total_scrap_qty
    / total_received_qty
) * 1000

# Count purchase orders and received quantities by supplier
supplier_order_summary = (
    purchase_orders
    .groupby("supplier_id")
    .agg(
        total_orders=("po_id", "count"),
        total_received_qty=("received_qty", "sum")
    )
    .reset_index()
)

# Count quality incidents and scrap quantities by supplier
supplier_quality_summary = (
    quality_incidents
    .groupby("supplier_id")
    .agg(
        total_incidents=("incident_id", "count"),
        total_scrap_qty=("scrap_qty", "sum")
    )
    .reset_index()
)

# Combine supplier order and quality information
quality_by_supplier = supplier_order_summary.merge(
    supplier_quality_summary,
    on="supplier_id",
    how="left"
)

# Replace missing values for suppliers with no quality incidents
quality_by_supplier[
    ["total_incidents", "total_scrap_qty"]
] = quality_by_supplier[
    ["total_incidents", "total_scrap_qty"]
].fillna(0)

# Calculate quality incident rate per 100 orders
quality_by_supplier["incident_rate_per_100_orders"] = (
    quality_by_supplier["total_incidents"]
    / quality_by_supplier["total_orders"]
) * 100

# Calculate scrap quantity per 1,000 received units
quality_by_supplier["scrap_per_1000_units"] = (
    quality_by_supplier["total_scrap_qty"]
    / quality_by_supplier["total_received_qty"]
) * 1000

# Sort suppliers from highest to lowest quality incident rate
quality_by_supplier = quality_by_supplier.sort_values(
    "incident_rate_per_100_orders",
    ascending=False
)

# Display overall results
print("\n--- QUALITY INCIDENT RATE ---")
print("Total Purchase Orders:", total_purchase_orders)
print("Total Quality Incidents:", total_quality_incidents)
print("Total Received Quantity:", total_received_qty)
print("Total Scrap Quantity:", total_scrap_qty)
print(
    f"Quality Incident Rate: "
    f"{quality_incident_rate:.2f} incidents per 100 orders"
)
print(
    f"Scrap Rate: "
    f"{scrap_rate_per_1000_units:.2f} units per 1,000 received units"
)

# Display suppliers with the highest quality incident rates
print("\n--- SUPPLIERS WITH HIGHEST QUALITY INCIDENT RATES ---")
print(
    quality_by_supplier.head(10).to_string(index=False)
)