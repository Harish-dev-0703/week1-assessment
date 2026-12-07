import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

marks = np.array([
    [85, 80, 78],
    [75, 82, 85],
    [90, 95, 88],
    [88, 78, 92]
])

weight = np.array([0.5,0.3,0.2])
print("Shape : ",marks.shape)
print("Average : ",np.mean(marks,axis=0))
print("Grace Mark : ",marks+5)
score = np.dot(marks,weight)
print("Weight Score : ",score)


df = pd.read_csv("employees.csv")
#print(df)

#print("INFO : ",df.info())
#print("DESCRIBE : ",df.describe())
#print("LOC : ",df.loc[3])
#print("ILOC : ",df.iloc[2,3])

df1 = pd.read_csv("employees1.csv")
df1["salary"]=df1["salary"].fillna(df1["salary"].median())
print(df1)
print(df1.isna().sum())
print(df1.duplicated().sum())
df1 = df1.drop_duplicates()
print(df1)
df1["salary"] = df1["salary"].astype(int)
df1["name"] = df1["name"].astype("string")
print(df1.info())
df1.to_csv("clean_employees.csv", index=False)

af=pd.read_csv("departments.csv")
bf=pd.read_csv("clean_employees.csv")
#print(af.groupby("department")["budget"].agg(["sum","min","max","mean"]))
result = bf.groupby("department")["salary"].agg(headcount="count",average="mean",maximum="max")
#print(result)

inner = pd.merge(af,result,on="department",how="inner")
#print(inner)

outer = pd.merge(af,result,on="department",how="outer")
#print(outer)

left = pd.merge(af,result,on="department",how="left")
#print(left)

no_employee = left[left["headcount"].isna()]
print(no_employee["department"])

avg_salary = bf.groupby("department")["salary"].mean()
plt.bar(avg_salary.index, avg_salary.values, label="Average Salary")

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()

plt.savefig("bar.png")
plt.show()

plt.hist(bf["salary"], bins=5, label="Salary Distribution")

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.legend()

plt.savefig("histogram.png")
plt.show()

plt.scatter(bf["age"], bf["salary"], label="Employees")

plt.title("Age vs Salary")
plt.xlabel("Age")
plt.ylabel("Salary")
plt.legend()

plt.savefig("scatter.png")
plt.show()


plt.plot(bf["department"].astype(str), bf["salary"],label="Department Salary")

plt.title("Salary Comparison")
plt.xlabel("Department Name")
plt.ylabel("Salary")
plt.legend()

plt.savefig("line.png")
plt.show()