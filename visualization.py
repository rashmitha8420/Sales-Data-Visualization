import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("sales_data.csv")

print(df.head())

sns.set_style("whitegrid")

###################################
# Line Chart
###################################

plt.figure(figsize=(8,5))

plt.plot(df["Month"],df["Sales"],marker='o')

plt.title("Monthly Sales")

plt.xlabel("Month")

plt.ylabel("Sales")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("output/line_chart.png")

plt.show()

###################################
# Bar Chart
###################################

plt.figure(figsize=(8,5))

plt.bar(df["Month"],df["Profit"])

plt.title("Monthly Profit")

plt.xlabel("Month")

plt.ylabel("Profit")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("output/bar_chart.png")

plt.show()

###################################
# Pie Chart
###################################

plt.figure(figsize=(7,7))

plt.pie(
df["Orders"],
labels=df["Month"],
autopct="%1.1f%%"
)

plt.title("Orders Distribution")

plt.savefig("output/pie_chart.png")

plt.show()

###################################
# Histogram
###################################

plt.figure(figsize=(8,5))

plt.hist(df["Sales"],bins=6)

plt.title("Sales Distribution")

plt.xlabel("Sales")

plt.ylabel("Frequency")

plt.savefig("output/histogram.png")

plt.show()

###################################
# Heatmap
###################################

plt.figure(figsize=(6,4))

sns.heatmap(
df[["Sales","Profit","Orders"]].corr(),
annot=True,
cmap="Blues"
)

plt.title("Correlation Heatmap")

plt.savefig("output/heatmap.png")

plt.show()