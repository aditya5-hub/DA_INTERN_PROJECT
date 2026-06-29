import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from tabulate import tabulate  # Table structure ke liye library import ki

# 1. Load the dataset using Pandas
df = pd.read_csv("covid19_top10_countries_dataframe.csv")

# Formatting Variables for Bold Text
BOLD = '\033[1m'
RESET = '\033[0m'

print(f"{BOLD}DataFrame{RESET}")
# tablefmt='grid' se lines waala table banega
print(tabulate(df.head(), headers='keys', tablefmt='grid', showindex=False))

print(f"\n{BOLD}Basic Information{RESET}")
df.info()

# 2. NumPy & Pandas Operations
# Calculate a custom Recovery Rate using NumPy's vectorization
df["Recovery_Rate_Pct"] = np.where(
    df["Confirmed"] > 0, (df["Recovered"] / df["Confirmed"]) * 100, 0
)

# Find descriptive statistics for numeric columns
print(f"\n{BOLD}Statistical Summary{RESET}")
# describe() ke liye showindex=True zaroori hai taaki mean, std, min dikhe
print(tabulate(df.describe(), headers='keys', tablefmt='grid', showindex=True))

# Identify the country with the highest mortality rate
highest_mortality = df.loc[df["Mortality_Rate_Pct"].idxmax()]
print(
    f"\n{BOLD}Country with highest mortality rate:{RESET} {highest_mortality['Country']} ({highest_mortality['Mortality_Rate_Pct']:.2f}%)"
)

# 3. Data Visualization using Matplotlib
plt.figure(figsize=(14, 6))

# Plot 1: Confirmed vs Deaths (Bar Chart)
plt.subplot(1, 2, 1)
x = np.arange(len(df["Country"]))
width = 0.35

plt.bar(x - width / 2, df["Confirmed"], width, label="Confirmed", color="skyblue")
plt.bar(x + width / 2, df["Deaths"], width, label="Deaths", color="salmon")

plt.xlabel("Country")
plt.ylabel("Number of Cases (Log Scale for better visibility)")
plt.title("Confirmed Cases vs Deaths per Country")
plt.xticks(x, df["Country"], rotation=45, ha="right")
plt.yscale("log")  # Using log scale because Confirmed is vastly larger than Deaths
plt.legend()

# Plot 2: Mortality Rate vs Recovery Rate (Line/Marker Plot)
plt.subplot(1, 2, 2)
plt.plot(
    df["Country"],
    df["Mortality_Rate_Pct"],
    marker="o",
    color="red",
    linewidth=2,
    label="Mortality Rate (%)",
)
plt.plot(
    df["Country"],
    df["Recovery_Rate_Pct"],
    marker="s",
    color="green",
    linewidth=2,
    label="Recovery Rate (%)",
)

plt.xlabel("Country")
plt.ylabel("Percentage (%)")
plt.title("Mortality vs Recovery Rates")
plt.xticks(rotation=45, ha="right")
plt.legend()

plt.tight_layout()
plt.show()