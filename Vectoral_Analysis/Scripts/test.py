import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import matplotlib.cm as cm

# ==== MOCK DATA ====
np.random.seed(42)
n = 10
df = pd.DataFrame({
    'Product': [f'Product {i+1}' for i in range(n)],
    'Price_Effect': np.random.uniform(-10, 10, n),
    'Volume_Effect': np.random.uniform(-20, 20, n),
    'Mix_Effect': np.random.uniform(-5, 5, n)
})

# ==== DATA ====
products = df['Product']
price = df['Price_Effect'].values
volume = df['Volume_Effect'].values
mix = df['Mix_Effect'].values

u = price
v = volume
w = mix

colors = cm.viridis((mix - mix.min()) / (mix.max() - mix.min()))

fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')

# ==== SIMMETRIC LIMIT ====
limit = max(abs(u).max(), abs(v).max(), abs(w).max()) * 1.4

ax.set_xlim(-limit, limit)
ax.set_ylim(-limit, limit)
ax.set_zlim(-limit, limit)

# ==== CLEAN LOOK ====
ax.xaxis.pane.fill = False
ax.yaxis.pane.fill = False
ax.zaxis.pane.fill = False
ax.grid(False)

# ==== DRAW custom axes ====
ax.plot([-limit, limit], [0, 0], [0, 0], color='black', linewidth=1)  # X-axis line
ax.plot([0, 0], [-limit, limit], [0, 0], color='black', linewidth=1)  # Y-axis line
ax.plot([0, 0], [0, 0], [-limit, limit], color='black', linewidth=1)  # Z-axis line

# ==== ARROWHEADS on axes ====
arrow_size = limit * 0.05

# X-axis arrow
ax.quiver(limit, 0, 0, arrow_size, 0, 0, color='black', arrow_length_ratio=0.3)
# Y-axis arrow
ax.quiver(0, limit, 0, 0, arrow_size, 0, color='black', arrow_length_ratio=0.3)
# Z-axis arrow
ax.quiver(0, 0, limit, 0, 0, arrow_size, color='black', arrow_length_ratio=0.3)

# ==== AXIS LABELS ====
ax.text(limit * 1.05, 0, 0, 'X (Price)', fontsize=12, ha='center', va='center')
ax.text(0, limit * 1.05, 0, 'Y (Volume)', fontsize=12, ha='center', va='center')
ax.text(0, 0, limit * 1.05, 'Z (Mix)', fontsize=12, ha='center', va='center')

# ==== DRAW vectors ====
for xi, yi, zi, color, product in zip(u, v, w, colors, products):
    ax.quiver(0, 0, 0, xi, yi, zi, length=1, normalize=False,
              arrow_length_ratio=0.05, color=color, alpha=0.8)
    label = f"{product}\n(P={xi:.1f}, V={yi:.1f}, M={zi:.1f})"
    ax.text(xi, yi, zi, label, fontsize=8, ha='left', va='bottom')

# ==== VIEW CONFIG ====
ax.set_title('PVM Analysis with custom axes and arrows')
ax.view_init(elev=20, azim=-45)

plt.show()
