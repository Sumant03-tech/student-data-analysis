import pandas as pd
import seaborn as sns 
import matplotlib.pyplot as plt
student = {
    "Name": ["Amit","Neha","Rahul","Priya","Karan","Sneha","Arjun","Anjali","Vivek","Pooja"],
    "Department" : ["CSE","CSE","ECE","ECE","EEE","EEE","CSE","ECE","EEE","CSE"],
    "Gender" : ["Male","Female","Male","Female","Male","Female","Male","Female","Male","Female"],
    "Python" : [85,92,70,78,60,95,88,83,72,91],
    "AI" : [90,88,72,82,65,94,86,85,68,93],
    "Math" : [80,91,68,80,62,96,90,81,70,89],
    "English" : [75,95,74,85,70,92,84,87,73,94]
}
df = pd.DataFrame(student)
df.to_csv("student_data.csv",index=False)

df = pd.read_csv("student_data.csv")

df["Total"] = df["Python"] + df["AI"] + df["Math"] + df["English"]
df["Average"] = (df["Total"] / 4).round(2)
df["Grade"] = df["Average"].apply(lambda x: "A" if x>=90 else "B" if x >= 75 else "C" if x >= 60 else "D")
df["Result"] = df["Average"].apply(lambda x : "Pass" if x >= 40 else "Fail")

print(df)
print("Highest Scorer:",df[df["Total"] == df["Total"].max()])
print("Lowest Scorer:",df[df["Total"] == df["Total"].min()])
print("Class Average:",df["Average"].mean().round(2))
print("Top 3 Students:",df.sort_values("Total", ascending=False).head(3))
print("Students Above Class Average:",df[df["Total"] > df["Total"].mean()])

print(df.groupby("Department")["Average"].mean())
print(df.groupby("Gender")["Average"].mean())
print(df.groupby("Department")["Total"].max())
print(df.groupby("Gender")["Name"].count())

df.to_csv("Student_report.csv",index=False)

df=pd.read_csv("Student_report.csv")

plt.figure(figsize=(6,4))

sns.countplot(x="Department",data=df)

plt.title("Department Distribution")
plt.xlabel("Department")
plt.savefig("countplot.png")

plt.show()

plt.figure(figsize=(6,4))

sns.barplot(x="Department",y="Average",data=df)

plt.title("Department vs Average")
plt.xlabel("Department")
plt.ylabel("Average")
plt.savefig("barplot.png")

plt.show()

plt.figure(figsize=(6,4))

sns.scatterplot(x="Python",y="AI",data=df)

plt.title("Python vs AI")
plt.xlabel("Python")
plt.ylabel("AI")
plt.savefig("scatterplot.png")

plt.show()

plt.figure(figsize=(6,4))

sns.lineplot(x="Name",y="Average",data=df,marker="o")

plt.title("Students vs Average")
plt.xlabel("Students")
plt.ylabel("Average Mark")
plt.savefig("lineplot.png")

plt.show()

plt.figure(figsize=(6,4))

sns.histplot(x="Average",data=df, bins=5, edgecolor="black")

plt.title("Average Marks")
plt.xlabel("Average")
plt.savefig("histplot.png")

plt.show()

plt.figure(figsize=(6,4))

sns.boxplot(x="Department",y="Average",data=df)

plt.title("Department vs Average")
plt.xlabel("Department")
plt.ylabel("Average")
plt.savefig("boxplot.png")

plt.show()

plt.figure(figsize=(6,4))

sns.heatmap(df.corr(numeric_only=True),annot=True,cmap="viridis")

plt.title("Correlation Matrix")
plt.savefig("heatmap.png")

plt.show()

g = sns.pairplot(df, hue="Department")

g.figure.savefig("pairplot.png")

plt.show()

print("\nStudent report generated successfully!")
print("CSV file saved.")
print("Graphs saved successfully.")
