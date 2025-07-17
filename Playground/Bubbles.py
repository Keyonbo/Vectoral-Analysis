import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np

np.random.seed(0)
n = 10
cost = np.random.uniform(200, 9000, n)
prob_success = np.random.uniform(30, 100, n)
smart_score = np.random.uniform(30, 80, n)
profit = np.random.uniform(10000, 100000, n)

colors = plt.cm.tab10(np.linspace(0, 1, n))

fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')

bubble_size = profit / profit.max() * 300

for xi, yi, zi, size, color in zip(cost, prob_success, smart_score, bubble_size, colors):
    # Рисуем сам пузырь
    ax.scatter(xi, yi, zi, s=size, color=color, alpha=0.8, edgecolors='w', linewidths=0.5)

    # Формируем строку с координатами
    label = f"(${xi:.0f}, {yi:.1f}%, {zi:.1f})"
    ax.text(xi, yi, zi, label, fontsize=8, ha='left', va='bottom')

# Устанавливаем нормальный вид
ax.view_init(elev=20, azim=-45)

ax.set_xlabel('Cost ($)')
ax.set_ylabel('Probability of Success (%)')
ax.set_zlabel('SMART Score')
ax.set_xlim(200, 9000)
ax.set_ylim(30, 100)
ax.set_zlim(30, 80)
ax.set_title('3D Bubble Chart with coordinate labels')

plt.show()
