import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import matplotlib.cm as cm

class CityVectorAnalysis:
    def __init__(self, csv_path):
        self.df = pd.read_csv(csv_path)
        self._prepare_data()

    def _prepare_data(self):
        self.area = self.df['Area_km2'].values / 100  # hundreds km²
        self.population = self.df['Population'].values / 1_000_000  # millions
        self.salary = self.df['Avg_Salary_USD'].values / 1_000  # thousands USD
        self.cities = self.df['City'].values
        self.salary_norm = (self.df['Avg_Salary_USD'] - self.df['Avg_Salary_USD'].min()) / (self.df['Avg_Salary_USD'].max() - self.df['Avg_Salary_USD'].min())
        self.colors = cm.viridis(self.salary_norm)

    def plot(self, figsize=(17, 13)):
        fig = plt.figure(figsize=figsize)
        ax = fig.add_subplot(111, projection='3d')

        x0 = np.zeros(len(self.df))
        y0 = np.zeros(len(self.df))
        z0 = np.zeros(len(self.df))

        u = self.area
        v = self.population
        w = self.salary

        for xi, yi, zi, ui, vi, wi, color, city in zip(x0, y0, z0, u, v, w, self.colors, self.cities):
            ax.quiver(xi, yi, zi, ui, vi, wi, length=1, normalize=False, arrow_length_ratio=0.05, color=color, alpha=0.8)
            ax.text(ui, vi, wi, city, fontsize=7, ha='left', va='bottom')

        ax.set_xlim(0, u.max() * 1.1)
        ax.set_ylim(0, v.max() * 1.1)
        ax.set_zlim(0, w.max() * 1.1)

        ax.set_xlabel('Area [hundreds km²]')
        ax.set_ylabel('Population [millions]')
        ax.set_zlabel('Avg Salary [thousands USD]')
        ax.set_title('3D Vector Analysis (scaled attributes with units)')

        plt.show()

