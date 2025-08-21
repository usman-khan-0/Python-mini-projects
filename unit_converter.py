"""
Enhanced Unit Converter
- Run the script and choose a conversion from the menu.
- Enter 'm' to show the menu again, or 'q' to quit.
"""
from typing import Callable, Tuple

# --- Conversion functions ---
def km_to_miles(km: float) -> float:
    return km * 0.621371

def miles_to_km(miles: float) -> float:
    return miles * 1.60934

def meters_to_feet(m: float) -> float:
    return m * 3.28084

def feet_to_meters(ft: float) -> float:
    return ft * 0.3048

def cm_to_inches(cm: float) -> float:
    return cm * 0.3937007874

def inches_to_cm(inches: float) -> float:
    return inches * 2.54

def c_to_f(c: float) -> float:
    return (c * 9/5) + 32

def f_to_c(f: float) -> float:
    return (f - 32) * 5/9

def c_to_k(c: float) -> float:
    return c + 273.15

def k_to_c(k: float) -> float:
    return k - 273.15

def kg_to_lbs(kg: float) -> float:
    return kg * 2.2046226218

def lbs_to_kg(lbs: float) -> float:
    return lbs * 0.45359237

def grams_to_ounces(g: float) -> float:
    return g * 0.03527396195

def ounces_to_grams(oz: float) -> float:
    return oz * 28.349523125

def liters_to_gallons(l: float) -> float:
    return l * 0.26417205236

def gallons_to_liters(gal: float) -> float:
    return gal * 3.785411784

def sq_meters_to_sq_feet(m2: float) -> float:
    return m2 * 10.76391041671

def sq_feet_to_sq_meters(ft2: float) -> float:
    return ft2 * 0.09290304

def hectares_to_acres(ha: float) -> float:
    return ha * 2.4710538147

def acres_to_hectares(ac: float) -> float:
    return ac * 0.40468564224

def kmh_to_mph(kph: float) -> float:
    return kph * 0.621371

def mph_to_kmh(mph: float) -> float:
    return mph * 1.609344

def knots_to_kmh(knots: float) -> float:
    return knots * 1.852

def nautical_miles_to_km(nmi: float) -> float:
    return nmi * 1.852

def pascal_to_atm(pa: float) -> float:
    return pa / 101325.0

def atm_to_pascal(atm: float) -> float:
    return atm * 101325.0

def joules_to_calories(j: float) -> float:
    # small calorie (thermochemical) = 4.184 J
    return j / 4.184

def bytes_to_kilobytes(bytes_val: float) -> float:
    return bytes_val / 1024.0

# --- Menu mapping ---
# map_id -> (description, function, input_unit, output_unit)
CONVERTERS = {
    1: ("Kilometers to Miles", km_to_miles, "km", "miles"),
    2: ("Miles to Kilometers", miles_to_km, "miles", "km"),
    3: ("Meters to Feet", meters_to_feet, "m", "ft"),
    4: ("Feet to Meters", feet_to_meters, "ft", "m"),
    5: ("Centimeters to Inches", cm_to_inches, "cm", "inches"),
    6: ("Inches to Centimeters", inches_to_cm, "inches", "cm"),
    7: ("Celsius to Fahrenheit", c_to_f, "°C", "°F"),
    8: ("Fahrenheit to Celsius", f_to_c, "°F", "°C"),
    9: ("Celsius to Kelvin", c_to_k, "°C", "K"),
    10: ("Kelvin to Celsius", k_to_c, "K", "°C"),
    11: ("Kilograms to Pounds", kg_to_lbs, "kg", "lbs"),
    12: ("Pounds to Kilograms", lbs_to_kg, "lbs", "kg"),
    13: ("Grams to Ounces", grams_to_ounces, "g", "oz"),
    14: ("Ounces to Grams", ounces_to_grams, "oz", "g"),
    15: ("Liters to Gallons (US)", liters_to_gallons, "L", "gal"),
    16: ("Gallons to Liters (US)", gallons_to_liters, "gal", "L"),
    17: ("Square Meters to Square Feet", sq_meters_to_sq_feet, "m²", "ft²"),
    18: ("Square Feet to Square Meters", sq_feet_to_sq_meters, "ft²", "m²"),
    19: ("Hectares to Acres", hectares_to_acres, "ha", "acres"),
    20: ("Acres to Hectares", acres_to_hectares, "acres", "ha"),
    21: ("Kilometers/hour to Miles/hour", kmh_to_mph, "km/h", "mph"),
    22: ("Miles/hour to Kilometers/hour", mph_to_kmh, "mph", "km/h"),
    23: ("Knots to km/h", knots_to_kmh, "knots", "km/h"),
    24: ("Nautical Miles to Kilometers", nautical_miles_to_km, "nmi", "km"),
    25: ("Pascal to Atmosphere", pascal_to_atm, "Pa", "atm"),
    26: ("Atmosphere to Pascal", atm_to_pascal, "atm", "Pa"),
    27: ("Joules to Calories (small)", joules_to_calories, "J", "cal"),
    28: ("Bytes to Kilobytes (1024)", bytes_to_kilobytes, "bytes", "KB"),
}

def print_menu() -> None:
    print("\n🌍 Enhanced Unit Converter (type 'q' to quit, 'm' to show menu)\n")
    categories = [
        ("Distance", [1,2,3,4,5,6,24]),
        ("Temperature", [7,8,9,10]),
        ("Weight", [11,12,13,14]),
        ("Volume", [15,16]),
        ("Area", [17,18,19,20]),
        ("Speed", [21,22,23]),
        ("Pressure / Energy / Storage", [25,26,27,28]),
    ]
    for title, ids in categories:
        print(f"{title}:")
        for i in ids:
            desc = CONVERTERS[i][0]
            print(f"  {i:2}. {desc}")
        print()

def parse_number(s: str) -> float:
    # allow commas in numbers like 1,234.56
    try:
        return float(s.replace(",", "").strip())
    except ValueError:
        raise

def run_converter() -> None:
    print_menu()
    while True:
        choice = input("Choose conversion number (or 'm' menu, 'q' quit): ").strip().lower()
        if choice == 'q':
            print("Goodbye 👋")
            break
        if choice == 'm' or choice == '':
            print_menu()
            continue
        if not choice.isdigit():
            print("❌ Invalid choice. Enter a number, 'm', or 'q'.")
            continue
        conv_id = int(choice)
        if conv_id not in CONVERTERS:
            print("❌ Invalid converter number. Enter 'm' to see the menu.")
            continue

        desc, func, in_unit, out_unit = CONVERTERS[conv_id]
        raw = input(f"Enter value in {in_unit} (or 'c' to cancel): ").strip().lower()
        if raw == 'c':
            print("Cancelled. Returning to menu.")
            continue
        try:
            value = parse_number(raw)
        except ValueError:
            print("❌ Invalid numeric value. Use digits, optional decimal point, commas allowed.")
            continue

        try:
            result = func(value)
            # choose formatting precision; for large/small values, show sensible format
            print(f"✅ {value} {in_unit} = {result:.6g} {out_unit}")
        except Exception as e:
            print(f"❌ Conversion failed: {e}")

if __name__ == "__main__":
    run_converter()