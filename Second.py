import os
import pandas as pd
import matplotlib.pyplot as plt

current_dir = os.path.dirname(os.path.abspath(__file__)) if '__file__' in locals() else '.'
excel_path = os.path.join(current_dir, 'پروژه 3.xlsx')

if not os.path.exists(excel_path):
    for file in os.listdir(current_dir):
        if file.startswith('پروژه 3') and file.endswith(('.xlsx', '.xls', '.csv')):
            excel_path = os.path.join(current_dir, file)
            break

if excel_path.endswith('.csv'):
    df = pd.read_csv(excel_path)
else:
    df = pd.read_excel(excel_path)

df.columns = df.columns.str.strip()
size_col = df.columns[0]
alg_cols = df.columns[1:4]

plt.figure(figsize=(10, 6))
for col in alg_cols:
    plt.plot(df[size_col].astype(str), df[col], marker='o', label=col)
plt.title('Linear Plot of Algorithms Execution Time')
plt.xlabel('Data Size')
plt.ylabel('Execution Time')
plt.legend()
plt.grid(True)
plt.show()

plt.figure(figsize=(10, 6))
x = range(len(df))
width = 0.2
for i, col in enumerate(alg_cols):
    plt.bar([pos + i * width for pos in x], df[col], width=width, label=col)
plt.title('Bar Chart of Algorithms Execution Time')
plt.xticks([pos + width for pos in x], df[size_col].astype(str))
plt.xlabel('Data Size')
plt.ylabel('Execution Time')
plt.legend()
plt.grid(axis='y')
plt.show()

plt.figure(figsize=(10, 6))
plt.boxplot([df[col] for col in alg_cols], labels=alg_cols)
plt.title('Box Plot of Algorithms Execution Time')
plt.ylabel('Execution Time')
plt.grid(axis='y')
plt.show()
