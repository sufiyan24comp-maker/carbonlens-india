"""Core calculation logic for CarbonLens India."""
from pathlib import Path
import pandas as pd

_df = pd.read_csv(Path(__file__).parent / "data" / "emission_factors.csv")
FACTORS = _df.set_index("activity")["kg_co2e_per_unit"].to_dict()

# Approx. India per-capita average: ~1.9 tonnes CO2e/year -> ~160 kg/month
INDIA_AVG_MONTHLY_KG = 160

TRAVEL_MODES = ["petrol_car", "two_wheeler", "auto_rickshaw", "bus", "metro_train", "flight"]
DIETS = ["diet_vegan", "diet_vegetarian", "diet_eggetarian", "diet_nonveg"]


def calculate_footprint(electricity_kwh, lpg_cylinders, travel_km, diet):
    """Return monthly footprint (kg CO2e) split by category.

    travel_km: dict like {"petrol_car": 100, "metro_train": 50}
    diet: one of DIETS
    """
    electricity = electricity_kwh * FACTORS["electricity"]
    cooking = lpg_cylinders * FACTORS["lpg"]
    travel = sum(km * FACTORS[mode] for mode, km in travel_km.items())
    food = FACTORS[diet] * 30
    breakdown = {
        "Electricity": round(electricity, 1),
        "Cooking (LPG)": round(cooking, 1),
        "Travel": round(travel, 1),
        "Food": round(food, 1),
    }
    breakdown["Total"] = round(sum(breakdown.values()), 1)
    return breakdown


def rule_based_tips(electricity_kwh, travel_km, diet, breakdown):
    """Simple tips with estimated monthly savings (kg CO2e)."""
    tips = []
    if electricity_kwh > 100:
        save = breakdown["Electricity"] * 0.2
        tips.append(f"Use LED bulbs, 5-star appliances and switch off standby devices: "
                    f"about 20% less electricity, saving ~{save:.0f} kg CO2/month.")
    car_km = travel_km.get("petrol_car", 0)
    if car_km > 50:
        shift = car_km * 0.3
        save = shift * (FACTORS["petrol_car"] - FACTORS["metro_train"])
        tips.append(f"Shift 30% of your car trips ({shift:.0f} km) to metro/bus or carpool: "
                    f"saves ~{save:.0f} kg CO2/month.")
    bike_km = travel_km.get("two_wheeler", 0)
    if bike_km > 200:
        tips.append("For longer commutes, bus or metro cuts emissions per km and saves fuel money.")
    if diet == "diet_nonveg":
        save = (FACTORS["diet_nonveg"] - FACTORS["diet_vegetarian"]) * 4 * 4
        tips.append(f"Going vegetarian 4 days a week saves ~{save:.0f} kg CO2/month.")
    if travel_km.get("flight", 0) > 500:
        tips.append("Replace short flights with train travel where possible: flights are the highest-emission mode per km.")
    if not tips:
        tips.append("Great job! Your footprint is already low. Keep tracking monthly.")
    return tips
