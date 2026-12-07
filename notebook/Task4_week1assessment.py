# %% [markdown]
# This project analyzes employee information,
# including salary, department, and city.

# %%
import pandas as pd
import time

# %%

df = pd.read_csv("data/employees.csv")
start = end = time.perf_counter()
result = df["salary"].mean()
end = time.perf_counter()
print("Average Salary:", result)
print("Execution Time:", end - start, "seconds")



