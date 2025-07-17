import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import matplotlib.cm as cm

# Data Load
df = pd.read_csv('City_Dataset.csv')

# Data Extraction and Normalization
area = df['Area_km2'].values / 100  
population = df['Population'].values / 1_000_000  
salary = df['Avg_Salary_USD'].values / 1_000  

cities = df['City'].values

# Colors setup with Based Salaries:
salary_norm = (df['Avg_Salary_USD'] - df['Avg_Salary_USD'].min()) / (df['Avg_Salary_USD'].max() - df['Avg_Salary_USD'].min())
colors = cm.viridis(salary_norm)

x0 = np.zeros(len(df))
y0 = np.zeros(len(df))
z0 = np.zeros(len(df))

u = area
v = population
w = salary

# Chart creation
fig = plt.figure(figsize=(17, 13))
ax = fig.add_subplot(111, projection='3d')

for xi, yi, zi, ui, vi, wi, color, city in zip(x0, y0, z0, u, v, w, colors, cities):
    ax.quiver(xi, yi, zi, ui, vi, wi, length=1, normalize=False, arrow_length_ratio=0.05, color=color, alpha=0.8)
    ax.text(ui, vi, wi, city, fontsize=7, ha='left', va='bottom')

# Limits Setup
ax.set_xlim(0, u.max() * 1.1)
ax.set_ylim(0, v.max() * 1.1)
ax.set_zlim(0, w.max() * 1.1)

# Axes Titles
ax.set_xlabel('Area [hundreds km²]')
ax.set_ylabel('Population [millions]')
ax.set_zlabel('Avg Salary [thousands USD]')
ax.set_title('3D Vector Analysis (scaled attributes with units)')

plt.show()
