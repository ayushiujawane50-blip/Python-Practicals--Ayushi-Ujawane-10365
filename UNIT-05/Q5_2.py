# Unit 5 - Q5.2

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["A","B","C","D","E","F","G","H","I","J",
             "K","L","M","N","O","P","Q","R","S","T"],
    "Math": [80,70,90,60,85,75,65,95,55,88,78,68,92,72,82,62,98,58,86,76],
    "Python": [85,75,95,65,90,80,70,98,60,92,82,72,96,76,86,66,99,62,88,78],
    "AI": [78,68,88,58,83,73,63,93,53,86,76,66,90,70,80,60,96,56,84,74],
    "DSA": [82,72,92,62,87,77,67,97,57,90,80,70,94,74,84,64,99,60,88,78],
    "English": [75,65,85,55,80,70,60,90,50,83,73,63,87,67,77,57,93,53,81,71]
}

df = pd.DataFrame(data)

subjects = ["Math", "Python", "AI", "DSA", "English"]

# Calculate total and percentage
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Grade calculation
def grade(p):
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print(df)
print("\nSubject Averages:")
print(df[subjects].mean())

# Chart 1: Bar Chart
avg = df[subjects].mean()

plt.figure(figsize=(8, 5))
bars = plt.bar(subjects, avg, label="Average Marks")
plt.title("Subject Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.legend()
plt.grid(axis="y")

for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2,
             bar.get_height(),
             round(bar.get_height(), 1),
             ha="center")

plt.savefig("bar_chart.png", dpi=300)
plt.show()

# Chart 2: Pie Chart
counts = df["Grade"].value_counts()

plt.figure(figsize=(7, 7))
plt.pie(counts, labels=counts.index,
        autopct="%1.1f%%",
        explode=[0.1] + [0] * (len(counts)-1))
plt.title("Grade Distribution")
plt.legend()
plt.savefig("pie_chart.png", dpi=300)
plt.show()

# Chart 3: Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=5, edgecolor="black")
plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid()
plt.savefig("histogram.png", dpi=300)
plt.show()

print("All charts saved successfully")
