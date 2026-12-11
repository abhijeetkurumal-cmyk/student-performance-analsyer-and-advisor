import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pyswip import Prolog

# 1. Load data with PANDAS
df = pd.read_csv('students.csv')
print("Data Loaded:")
print(df.head())

# 2. Calculate with NUMPY
df['Total'] = df['Maths'] + df['Science'] + df['English']
df['Percentage'] = df['Total'] / 3

# Numpy calculations
avg_percentage = np.mean(df['Percentage'])
max_marks = np.max(df['Total'])
min_marks = np.min(df['Total'])

print("\nNUMPY Analysis:")
print(f"Average Percentage of class: {avg_percentage:.2f}%")
print(f"Highest Total: {max_marks}")
print(f"Lowest Total: {min_marks}")

# 3. Plot with MATPLOTLIB
# 3. Plot with MATPLOTLIB - LinkedIn Pro Version
plt.figure(figsize=(8,5))
colors = ['#2ecc71' if x >= 60 else '#e74c3c' for x in df['Percentage']]
plt.bar(df['Name'], df['Percentage'], color=colors)
plt.axhline(avg_percentage, color='orange', linestyle='--', linewidth=2, label=f'Class Avg: {avg_percentage:.1f}%')
plt.title('Student Performance Analysis - Python + Prolog', fontsize=14, fontweight='bold')
plt.ylabel('Percentage %')
plt.xlabel('Students')
plt.ylim(0,100)
plt.legend()
for i, v in enumerate(df['Percentage']):
    plt.text(i, v+2, f"{v:.1f}%", ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig('performance_chart_final.png', dpi=300)
print("Chart saved as performance_chart_final.png")
plt.show()

# 4. Connect with PROLOG
prolog = Prolog()

# Example: assert marks for one student
prolog.assertz("marks(75)")

# Query category
for result in prolog.query("category(X)"):
    print("Category:", result["X"])
