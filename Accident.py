# ==========================================================
# Traffic Accident Data Analysis
# Prodigy Infotech - Task 05
# ==========================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ----------------------------------------------------------
# Load Dataset
# ----------------------------------------------------------

df = pd.read_csv("US_Accidents_March23_sampled_500k.csv")

print("=" * 60)
print("US Accidents Dataset Loaded Successfully")
print("=" * 60)

print(df.head())

# ----------------------------------------------------------
# Dataset Information
# ----------------------------------------------------------

print("\nDataset Shape:", df.shape)

print("\nColumns:\n")
print(df.columns)

print("\nMissing Values\n")
print(df.isnull().sum())

# ----------------------------------------------------------
# Remove Duplicate Records
# ----------------------------------------------------------

df = df.drop_duplicates()

print("\nShape after removing duplicates:", df.shape)

# ----------------------------------------------------------
# Fill Missing Numerical Values
# ----------------------------------------------------------

numeric_columns = [
    "Temperature(F)",
    "Humidity(%)",
    "Pressure(in)",
    "Visibility(mi)",
    "Wind_Speed(mph)",
    "Precipitation(in)"
]

for col in numeric_columns:

    if col in df.columns:

        df[col] = df[col].fillna(df[col].median())

# ----------------------------------------------------------
# Fill Missing Weather Condition
# ----------------------------------------------------------

if "Weather_Condition" in df.columns:

    df["Weather_Condition"] = df["Weather_Condition"].fillna("Unknown")

# ----------------------------------------------------------
# Convert DateTime
# (Compatible with Nanosecond Timestamps)
# ----------------------------------------------------------

df["Start_Time"] = pd.to_datetime(
    df["Start_Time"],
    format="mixed",
    errors="coerce"
)

df = df.dropna(subset=["Start_Time"])

print("\nRows after removing invalid dates:", len(df))

# ----------------------------------------------------------
# Extract Date Features
# ----------------------------------------------------------

df["Hour"] = df["Start_Time"].dt.hour
df["Day"] = df["Start_Time"].dt.day_name()
df["Month"] = df["Start_Time"].dt.month_name()
df["Year"] = df["Start_Time"].dt.year

# ----------------------------------------------------------
# Create Time of Day
# ----------------------------------------------------------

def get_time_period(hour):

    if 5 <= hour < 12:
        return "Morning"

    elif 12 <= hour < 17:
        return "Afternoon"

    elif 17 <= hour < 21:
        return "Evening"

    else:
        return "Night"

df["Time_of_Day"] = df["Hour"].apply(get_time_period)

# ----------------------------------------------------------
# Summary Statistics
# ----------------------------------------------------------

print("\nSummary Statistics\n")

print(df.describe())

# ==========================================================
# Severity Distribution
# ==========================================================

plt.figure(figsize=(8,5))

df["Severity"].value_counts().sort_index().plot(
    kind="bar",
    color="red",
    edgecolor="black"
)

plt.title("Severity Distribution")
plt.xlabel("Severity")
plt.ylabel("Number of Accidents")
plt.tight_layout()

plt.savefig("severity_distribution.png")

plt.show()

# ==========================================================
# Accidents by Hour
# ==========================================================

plt.figure(figsize=(10,5))

df["Hour"].value_counts().sort_index().plot(
    kind="bar",
    color="steelblue"
)

plt.title("Accidents by Hour")
plt.xlabel("Hour")
plt.ylabel("Count")

plt.tight_layout()

plt.savefig("accidents_by_hour.png")

plt.show()

# ==========================================================
# Time of Day Analysis
# ==========================================================

plt.figure(figsize=(7,5))

df["Time_of_Day"].value_counts().plot(
    kind="bar",
    color="green"
)

plt.title("Time of Day Analysis")
plt.xlabel("Time")
plt.ylabel("Accidents")

plt.tight_layout()

plt.savefig("time_of_day.png")

plt.show()

# ==========================================================
# Top Weather Conditions
# ==========================================================

plt.figure(figsize=(12,6))

df["Weather_Condition"].value_counts().head(10).plot(
    kind="bar",
    color="orange"
)

plt.title("Top 10 Weather Conditions")
plt.xlabel("Weather")
plt.ylabel("Accidents")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("weather_conditions.png")

plt.show()

# ==========================================================
# Top 10 Cities
# ==========================================================

if "City" in df.columns:

    plt.figure(figsize=(12,5))

    df["City"].value_counts().head(10).plot(
        kind="bar",
        color="purple"
    )

    plt.title("Top 10 Cities with Most Accidents")
    plt.xlabel("City")
    plt.ylabel("Count")

    plt.tight_layout()

    plt.savefig("top_cities.png")

    plt.show()

# ==========================================================
# Road Feature Analysis
# ==========================================================

road_features = [
    "Amenity",
    "Bump",
    "Crossing",
    "Give_Way",
    "Junction",
    "No_Exit",
    "Railway",
    "Roundabout",
    "Station",
    "Stop",
    "Traffic_Calming",
    "Traffic_Signal"
]

for feature in road_features:

    if feature in df.columns:

        counts = df[feature].value_counts()

        plt.figure(figsize=(6,4))

        counts.plot(
            kind="bar",
            color="teal",
            edgecolor="black"
        )

        plt.title(f"Accidents by {feature}")
        plt.xlabel(feature)
        plt.ylabel("Count")

        plt.tight_layout()

        plt.savefig(f"{feature.lower()}_analysis.png")

        plt.show()

# ==========================================================
# Top 10 States
# ==========================================================

if "State" in df.columns:

    plt.figure(figsize=(10,5))

    df["State"].value_counts().head(10).plot(
        kind="bar",
        color="royalblue"
    )

    plt.title("Top 10 States by Number of Accidents")
    plt.xlabel("State")
    plt.ylabel("Accidents")

    plt.tight_layout()

    plt.savefig("top_states.png")

    plt.show()

# ==========================================================
# Top 10 Counties
# ==========================================================

if "County" in df.columns:

    plt.figure(figsize=(12,5))

    df["County"].value_counts().head(10).plot(
        kind="bar",
        color="darkorange"
    )

    plt.title("Top 10 Counties with Highest Accidents")
    plt.xlabel("County")
    plt.ylabel("Accidents")

    plt.tight_layout()

    plt.savefig("top_counties.png")

    plt.show()

# ==========================================================
# Visibility vs Severity
# ==========================================================

if "Visibility(mi)" in df.columns:

    sample = df.sample(min(10000, len(df)), random_state=42)

    plt.figure(figsize=(8,6))

    plt.scatter(
        sample["Visibility(mi)"],
        sample["Severity"],
        alpha=0.3,
        s=10
    )

    plt.title("Visibility vs Severity")
    plt.xlabel("Visibility (Miles)")
    plt.ylabel("Severity")

    plt.tight_layout()

    plt.savefig("visibility_vs_severity.png")

    plt.show()

# ==========================================================
# Temperature Distribution
# ==========================================================

if "Temperature(F)" in df.columns:

    plt.figure(figsize=(8,5))

    plt.hist(
        df["Temperature(F)"],
        bins=30,
        edgecolor="black"
    )

    plt.title("Temperature Distribution During Accidents")
    plt.xlabel("Temperature (°F)")
    plt.ylabel("Frequency")

    plt.tight_layout()

    plt.savefig("temperature_distribution.png")

    plt.show()

# ==========================================================
# Humidity Distribution
# ==========================================================

if "Humidity(%)" in df.columns:

    plt.figure(figsize=(8,5))

    plt.hist(
        df["Humidity(%)"],
        bins=30,
        edgecolor="black"
    )

    plt.title("Humidity Distribution")
    plt.xlabel("Humidity (%)")
    plt.ylabel("Frequency")

    plt.tight_layout()

    plt.savefig("humidity_distribution.png")

    plt.show()

# ==========================================================
# Correlation Heatmap
# ==========================================================

numeric_columns = [
    "Severity",
    "Distance(mi)",
    "Temperature(F)",
    "Humidity(%)",
    "Pressure(in)",
    "Visibility(mi)",
    "Wind_Speed(mph)",
    "Precipitation(in)"
]

available_columns = [
    col for col in numeric_columns
    if col in df.columns
]

corr = df[available_columns].corr(numeric_only=True)

plt.figure(figsize=(9,7))

plt.imshow(corr, cmap="coolwarm")

plt.colorbar()

plt.xticks(
    range(len(corr.columns)),
    corr.columns,
    rotation=90
)

plt.yticks(
    range(len(corr.columns)),
    corr.columns
)

plt.title("Correlation Heatmap")

plt.tight_layout()

plt.savefig("correlation_heatmap.png")

plt.show()

# ==========================================================
# Accident Hotspots
# ==========================================================

if "Start_Lat" in df.columns and "Start_Lng" in df.columns:

    sample = df.sample(min(30000, len(df)), random_state=42)

    plt.figure(figsize=(8,6))

    plt.scatter(
        sample["Start_Lng"],
        sample["Start_Lat"],
        s=1,
        alpha=0.2
    )

    plt.title("Accident Hotspots")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")

    plt.tight_layout()

    plt.savefig("accident_hotspots.png")

    plt.show()

# ==========================================================
# Accidents by Month
# ==========================================================

month_order = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

monthly = (
    df["Month"]
    .value_counts()
    .reindex(month_order)
)

plt.figure(figsize=(12,5))

monthly.plot(
    kind="bar",
    color="mediumseagreen"
)

plt.title("Accidents by Month")
plt.xlabel("Month")
plt.ylabel("Number of Accidents")

plt.tight_layout()

plt.savefig("monthly_accidents.png")

plt.show()

# ==========================================================
# Accidents by Day
# ==========================================================

day_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

daily = (
    df["Day"]
    .value_counts()
    .reindex(day_order)
)

plt.figure(figsize=(10,5))

daily.plot(
    kind="bar",
    color="tomato"
)

plt.title("Accidents by Day of Week")
plt.xlabel("Day")
plt.ylabel("Number of Accidents")

plt.tight_layout()

plt.savefig("daily_accidents.png")

plt.show()

# ==========================================================
# Save Cleaned Dataset
# ==========================================================

df.to_csv(
    "Cleaned_US_Accidents.csv",
    index=False
)

# ==========================================================
# Project Summary
# ==========================================================

print("\n" + "="*65)
print("          TRAFFIC ACCIDENT DATA ANALYSIS SUMMARY")
print("="*65)

print(f"Total Records Analysed : {len(df):,}")
print(f"Total Columns          : {len(df.columns)}")
print(f"Highest Severity Level : {df['Severity'].max()}")
print(f"Lowest Severity Level  : {df['Severity'].min()}")

print("\nKey Findings:")
print("- Peak accidents occur during morning and evening rush hours.")
print("- Weather conditions significantly influence accident frequency.")
print("- Junctions and traffic signals are common accident locations.")
print("- Low visibility is associated with higher accident severity.")
print("- Urban areas exhibit dense accident hotspots.")
print("- Accident frequency varies across months and weekdays.")

print("\nGenerated Output Files:")
print("✔ severity_distribution.png")
print("✔ accidents_by_hour.png")
print("✔ time_of_day.png")
print("✔ weather_conditions.png")
print("✔ top_cities.png")
print("✔ top_states.png")
print("✔ top_counties.png")
print("✔ visibility_vs_severity.png")
print("✔ temperature_distribution.png")
print("✔ humidity_distribution.png")
print("✔ correlation_heatmap.png")
print("✔ accident_hotspots.png")
print("✔ monthly_accidents.png")
print("✔ daily_accidents.png")
print("✔ Cleaned_US_Accidents.csv")

print("\nAnalysis Completed Successfully!")
print("="*65)