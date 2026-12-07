import pandas as pd

df = pd.read_csv("employees.csv")
#print(df)

cap = 8000
extras=100
salary = df["salary"]

def bonus(salary,rate=0.1,*extras,**options):
    result = salary * rate + sum(extras)

    if "extras" in options:
        result = result + options["extras"]

    if "cap" in options:
        result = result.clip(upper=options["cap"])

    return result

df["bonus"] = bonus(salary,extras=extras,cap=cap)
#print(df[["salary","bonus"]])

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def getdisplay(self):
        return f"Name: {self.name}, Salary:{self.salary}, Annual Salary : {self.salary * 12}"
        
class Manager(Employee):
    def __init__(self,name,salary,team_size):
        super().__init__(name,salary)
        self.team_size = team_size

    def getdisplay(self):
        return f"Name: {self.name}, Salary:{self.salary}, Annual Salary : {self.salary * 12}, Team Size : {self.team_size}"

for index,rows in df.iterrows():
    emp = Employee(rows["name"],rows["salary"])
    #print(emp.getdisplay())

mgn = Manager(df.loc[6,"name"],df.loc[0,"salary"],5)
#print(mgn.getdisplay())

class InvalidSalaryError(Exception):
    pass

def salary(name,salary):
    try:

        if salary < 0:
            raise InvalidSalaryError("The Salary is in negative")
        
        #print("Salary In Positive",salary)

    except InvalidSalaryError as e:
        print(e) 

    finally:
        print("Transaction complete")
    
salary("Arun",-500)

above = [name for name,sal in zip(df["name"],df["salary"]) if sal > 50000]
print("Above 50000 : ",above)

#up = df["salary"]
res = list(map(lambda sal:sal*10/100,df["salary"]))
df["salary"]=df["salary"]+res
#print(df)

res1 = list(filter(lambda city:city[1]=="Chennai",zip(df["name"],df["city"])))
names= [name for name,city in res1]
print("Chennai : ",names)

for sal in df["salary"]:

    if sal == 0:
        continue

    if sal > 85000:
        break

    #print(sal)