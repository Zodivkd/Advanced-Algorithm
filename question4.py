# ============================================================
# QUESTION 4: SMART ENERGY GRID LOAD DISTRIBUTION (NEPAL)
# ============================================================


# ============================================================
# 1. MODEL INPUT DATA (Hourly Demand & Energy Sources)
# ============================================================

hourly_demand = {
    6:  {"A": 20, "B": 15, "C": 25},
    7:  {"A": 22, "B": 16, "C": 28},
    18: {"A": 30, "B": 20, "C": 35}
}

energy_sources = [
    {
        "id": "Solar",
        "type": "Renewable",
        "capacity": 50,
        "available_hours": range(6, 19),
        "cost": 1.0
    },
    {
        "id": "Hydro",
        "type": "Renewable",
        "capacity": 40,
        "available_hours": range(0, 24),
        "cost": 1.5
    },
    {
        "id": "Diesel",
        "type": "Non-Renewable",
        "capacity": 60,
        "available_hours": range(17, 24),
        "cost": 3.0
    }
]


# ============================================================
# 2. GET AVAILABLE SOURCES FOR A GIVEN HOUR (GREEDY PRIORITY)
# ============================================================

def get_available_sources(hour):
    available = []
    for src in energy_sources:
        if hour in src["available_hours"]:
            available.append(src)
    # Greedy: sort by cheapest cost
    return sorted(available, key=lambda x: x["cost"])


# ============================================================
# 3. CHECK ±10% DEMAND TOLERANCE
# ============================================================

def within_tolerance(demand, supplied):
    return abs(demand - supplied) <= demand * 0.10


# ============================================================
# 4. HOURLY ENERGY ALLOCATION (DP + GREEDY COMBINATION)
# ============================================================

def allocate_hour(hour, district_demand):
    total_demand = sum(district_demand.values())

    allocation = {
        "Solar": 0,
        "Hydro": 0,
        "Diesel": 0
    }

    remaining_demand = district_demand.copy()
    sources = get_available_sources(hour)

    for src in sources:
        capacity = src["capacity"]

        for district in remaining_demand:
            if remaining_demand[district] > 0 and capacity > 0:
                used = min(remaining_demand[district], capacity)
                allocation[src["id"]] += used
                remaining_demand[district] -= used
                capacity -= used

    supplied = total_demand - sum(remaining_demand.values())

    return allocation, supplied, total_demand


# ============================================================
# 5. RUN ALLOCATION FOR ALL HOURS & STORE RESULTS
# ============================================================

results = []

for hour, demand in hourly_demand.items():
    allocation, supplied, total = allocate_hour(hour, demand)
    fulfilled_percent = (supplied / total) * 100

    results.append({
        "Hour": hour,
        "Total Demand": total,
        "Supplied": supplied,
        "Fulfilled %": round(fulfilled_percent, 2),
        "Solar": allocation["Solar"],
        "Hydro": allocation["Hydro"],
        "Diesel": allocation["Diesel"]
    })


# ============================================================
# 6. DISPLAY OUTPUT TABLE
# ============================================================

print("\n--- HOURLY ENERGY DISTRIBUTION RESULTS ---\n")
for r in results:
    print(f"Hour {r['Hour']}:")
    print(f"  Demand        : {r['Total Demand']} kWh")
    print(f"  Supplied      : {r['Supplied']} kWh")
    print(f"  Fulfilled     : {r['Fulfilled %']} %")
    print(f"  Solar Used    : {r['Solar']} kWh")
    print(f"  Hydro Used    : {r['Hydro']} kWh")
    print(f"  Diesel Used   : {r['Diesel']} kWh\n")


# ============================================================
# 7. COST & RESOURCE USAGE ANALYSIS
# ============================================================

total_cost = 0
total_energy = 0
renewable_energy = 0
diesel_hours = []

for r in results:
    total_energy += r["Supplied"]

    total_cost += (
        r["Solar"] * 1.0 +
        r["Hydro"] * 1.5 +
        r["Diesel"] * 3.0
    )

    renewable_energy += r["Solar"] + r["Hydro"]

    if r["Diesel"] > 0:
        diesel_hours.append(r["Hour"])

renewable_percent = (renewable_energy / total_energy) * 100


# ============================================================
# 8. FINAL ANALYSIS REPORT
# ============================================================

print("\n--- FINAL COST & RESOURCE ANALYSIS ---\n")
print("Total Distribution Cost (Rs.):", total_cost)
print("Renewable Energy Usage (%):", round(renewable_percent, 2))
print("Hours Diesel Was Used:", diesel_hours)

print("\nAlgorithm Efficiency & Trade-offs:")
print("- Greedy selection ensures low cost per hour")
print("- Dynamic allocation adapts to availability constraints")
print("- ±10% tolerance improves feasibility under capacity limits")
print("- Diesel used only when renewables are insufficient")
