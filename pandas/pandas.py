import pandas as pd

df = pd.read_csv("data.csv")

print("Original DataFrame:")
print(df)

sum_salary = df['sal'].sum()
average_salary = df['sal'].mean()

print(f"\nSum of salaries: {sum_salary}")
print(f"Average salary: {average_salary}")

grouped_df = df.groupby('empno')['sal'].sum().reset_index()

print("\nGrouped DataFrame:")
print(grouped_df)