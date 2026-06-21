# PRODIGY_DS_05
# Traffic Accident Data Analysis
## Project Overview

This project analyzes the **US Accidents (March 2023)** dataset to identify patterns related to road conditions, weather, visibility, and time of day. The project uses Python for data preprocessing, exploratory data analysis (EDA), and visualization to uncover accident trends and contributing factors.

---

## Objective

The primary objectives of this project are:

* Analyze traffic accident data.
* Identify accident patterns based on weather conditions.
* Study the impact of road features on accidents.
* Analyze accidents by hour, day, and month.
* Visualize accident hotspots using geographical coordinates.
* Generate meaningful insights through data visualization.

---

## Dataset

**Dataset Name:**
US_Accidents_March23_sampled_500k.csv

**Number of Records:**
500,000

**Number of Columns:**
46

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib

---

## Project Structure

```text
Traffic_Accident_Analysis/
│
├── US_Accidents_March23_sampled_500k.csv
├── Accident_Analysis.py
├── README.md
├── Report.docx
│
├── severity_distribution.png
├── accidents_by_hour.png
├── time_of_day.png
├── weather_conditions.png
├── top_cities.png
├── top_states.png
├── top_counties.png
├── visibility_vs_severity.png
├── temperature_distribution.png
├── humidity_distribution.png
├── correlation_heatmap.png
├── accident_hotspots.png
├── monthly_accidents.png
├── daily_accidents.png
│
└── Cleaned_US_Accidents.csv
```

---

## Features Implemented

* Data Cleaning
* Missing Value Handling
* Duplicate Removal
* Datetime Conversion
* Feature Engineering
* Time of Day Analysis
* Weather Condition Analysis
* Road Feature Analysis
* Severity Distribution
* State-wise Analysis
* City-wise Analysis
* County-wise Analysis
* Visibility Analysis
* Correlation Heatmap
* Accident Hotspot Visualization
* Monthly Accident Analysis
* Daily Accident Analysis
* Export of Cleaned Dataset

---

## Output Files

The program generates the following outputs automatically:

* severity_distribution.png
* accidents_by_hour.png
* time_of_day.png
* weather_conditions.png
* top_cities.png
* top_states.png
* top_counties.png
* visibility_vs_severity.png
* temperature_distribution.png
* humidity_distribution.png
* correlation_heatmap.png
* accident_hotspots.png
* monthly_accidents.png
* daily_accidents.png
* Cleaned_US_Accidents.csv

---

## How to Run the Project

### Step 1

Install the required libraries:

```bash
pip install pandas numpy matplotlib
```

### Step 2

Place the dataset file (`US_Accidents_March23_sampled_500k.csv`) in the same folder as `Accident_Analysis.py`.

### Step 3

Run the Python script:

```bash
python Accident_Analysis.py
```

### Step 4

After execution, all graphs and the cleaned dataset will be generated automatically in the project folder.

---

## Key Insights

* Most accidents occur during morning and evening rush hours.
* Weather conditions significantly influence accident frequency.
* Low visibility is associated with more severe accidents.
* Junctions and traffic signals are common accident locations.
* Urban areas show a higher concentration of accidents.
* Accident hotspots can be identified using latitude and longitude.

---

## Conclusion

This project demonstrates the use of Python for traffic accident data analysis through data preprocessing, visualization, and exploratory data analysis. The insights obtained can help improve road safety planning and support data-driven decision-making.

Task-05: Traffic Accident Data Analysis
