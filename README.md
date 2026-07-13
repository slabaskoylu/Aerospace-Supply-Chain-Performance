# Aerospace Supply Chain Performance Analysis

## Project Overview

This project analyzes the operational and supplier performance of a synthetic aerospace supply chain using Python and Pandas.

The dataset represents an aerospace manufacturer or Tier-1 supplier operating under conditions such as:

* High-value and low-volume parts
* Long and variable supplier lead times
* Strict service-level requirements
* High part criticality
* Costly inventory
* Quality and compliance risks

The objective is to evaluate end-to-end supply chain performance through inventory availability, service levels, supplier delivery reliability, lead time variability, and quality performance.

---

## Business Questions

The analysis focuses on the following questions:

* Are parts available when demand occurs?
* What percentage of demand remains unfulfilled?
* Are critical parts receiving higher service levels?
* How much value is held in inventory?
* What percentage of inventory is blocked?
* Are suppliers delivering orders on time and in full?
* How consistent are supplier lead times?
* Which suppliers have the highest quality incident rates?

---

## Dataset

The project uses four CSV files:

### `parts_master.csv`

Contains reference data for 300 aerospace parts, including:

* Part family
* Criticality class
* Unit cost
* Lead time
* Primary supplier
* Supplier risk class
* Repairability
* Shelf life

### `supply_chain_history.csv`

Contains 280,800 weekly site-part observations, including:

* Consumption
* On-hand inventory
* Backorders
* Blocked inventory
* Planned maintenance
* Forecast quantity and type

### `purchase_orders.csv`

Contains 29,666 purchase orders, including:

* Supplier and site information
* Order date
* Promised date
* Receipt date
* Ordered and received quantities

### `quality_incidents.csv`

Contains 368 quality incidents, including:

* Supplier and part information
* Defect severity
* Defect type
* Scrap quantity

---

## Data Validation

Before calculating the KPIs, the datasets were checked for:

* Missing values
* Duplicate records
* Invalid identifiers
* Negative quantities
* Inconsistent dates
* Inventory inconsistencies
* Referential integrity problems

No duplicate records, negative quantities, invalid identifiers, or inconsistent inventory values were found.

Missing values in `shelf_life_days` were retained because shelf life is only applicable to certain parts.

---

## Key Performance Indicators

The following KPIs were calculated:

### Operational and Inventory Performance

* Part Availability Rate
* Backorder Rate
* Service Level by Criticality
* Inventory Value
* Blocked Stock Percentage

### Supplier Performance

* On-Time In-Full
* Lead Time Variability
* Quality Incident Rate

---

## KPI Results

Part Availability Rate: 99.29%

Backorder Rate: 0.97%

Service Level – Class A: 99.55%

Service Level – Class B: 99.35%

Service Level – Class C: 98.81%

Average Weekly Inventory Value: 86,864,327.46

Latest Inventory Value: 85,077,026.13

Average Weekly Blocked Stock: 0.11%

Latest Blocked Stock: 0.08%

On-Time Rate: 44.15%

In-Full Rate: 88.69%

Overall OTIF Rate: 39.74%

Average Lead Time: 42.97 days

Lead Time Standard Deviation: 15.86 days

Lead Time Coefficient of Variation: 36.91%

Quality Incident Rate: 1.24 incidents per 100 orders

Scrap Rate: 1.08 units per 1,000 received units


The dataset does not specify a currency, so inventory values are presented without a currency symbol.

---

## Inventory Value by Criticality

The latest inventory snapshot corresponds to December 23, 2024.

Criticality Class A Inventory Value: 26,757,445.60

Criticality Class B Inventory Value: 37,197,331.15

Criticality Class C Inventory Value: 21,122,249.38

Total Inventory Value: 85,077,026.13

---

## Main Findings

### Strong inventory availability

The Part Availability Rate is 99.29%, while the Backorder Rate is below 1%.

This indicates that usable inventory is available in most observations where demand exists.

### Higher service levels for critical parts

Class A parts have the highest service level at 99.55%.

Service performance gradually decreases across Classes B and C, suggesting that more critical parts are prioritized.

### Low blocked inventory

The average Blocked Stock Percentage is only 0.11%.

In the latest inventory snapshot, 40 out of 49,546 on-hand units were blocked.

### Delivery timing is the main supplier weakness

The In-Full Rate is relatively high at 88.69%, but the On-Time Rate is only 44.15%.

As a result, the overall OTIF Rate is 39.74%.

This suggests that suppliers generally deliver most of the ordered quantity but frequently miss promised delivery dates.

### Lead times are highly variable

The average lead time is 42.97 days, with a standard deviation of 15.86 days.

The coefficient of variation is 36.91%, indicating considerable uncertainty in supplier delivery times.

### Suppliers requiring attention

`SUP033` shows particularly weak delivery performance, with:

* 3.01% OTIF
* 97.37-day average lead time
* 131-day maximum lead time

`SUP023` also appears among the suppliers with low OTIF performance and has the highest quality incident rate at 2.50 incidents per 100 orders.

---

## Technologies Used

* Python
* Pandas
* Visual Studio Code
* Git
* GitHub

---

## Dataset source: [Aerospace Supply Chain Performance & Forecasting](https://www.kaggle.com/datasets/robertocarlost/aerospace-supply-chain-performance-and-forecasting/data)


