from logger import LoggerFactory

logger = LoggerFactory.get_logger("AppLogger")
logger.info("Запуск App.py...")

import dash
from dash import dcc, html
import plotly.express as px
import pandas as pd
import numpy as np

# ==== MOCK DATA ====
logger.info("Генерация mock данных для графика")
np.random.seed(42)
n = 10
df = pd.DataFrame({
    'Product': [f'Product {i+1}' for i in range(n)],
    'Price_Effect': np.random.uniform(-10, 10, n),
    'Volume_Effect': np.random.uniform(-20, 20, n),
    'Mix_Effect': np.random.uniform(-5, 5, n)
})
logger.info(f"Данные сгенерированы: {n} строк")

# ==== Plotly 3D scatter ====
logger.info("Создание 3D scatter графика")
fig = px.scatter_3d(
    df,
    x='Price_Effect',
    y='Volume_Effect',
    z='Mix_Effect',
    text='Product',
    color='Mix_Effect',
    color_continuous_scale='Viridis',
    opacity=0.8
)

fig.update_traces(marker=dict(size=8), selector=dict(mode='markers'))

fig.update_layout(
    scene=dict(
        xaxis_title='Price Effect',
        yaxis_title='Volume Effect',
        zaxis_title='Mix Effect',
        xaxis=dict(showspikes=False, zeroline=True, showline=True, mirror=True),
        yaxis=dict(showspikes=False, zeroline=True, showline=True, mirror=True),
        zaxis=dict(showspikes=False, zeroline=True, showline=True, mirror=True),
    ),
    title='Interactive PVM Analysis',
    margin=dict(l=0, r=0, b=0, t=40)
)

# ==== Dash App ====
app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("PVM 3D Analysis Dashboard"),
    dcc.Graph(figure=fig)
])

if __name__ == '__main__':
    logger.info("Запускаем веб-сервер Dash на http://localhost:8050")
    app.run(debug=True, port=8050)
    logger.info("Веб-сервер Dash завершил работу")
