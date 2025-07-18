from logger import LoggerFactory

logger = LoggerFactory.get_logger("AppLogger")
logger.info("Запуск App.py...")

import dash
from dash import dcc, html
import plotly.express as px
import pandas as pd

from pvm_utils import compute_pvm_metrics

logger.info("Чтение данных из fruit_sales.csv")
df = pd.read_csv("Data/fruit_sales.csv")

logger.info("Вычисление эффектов PVM в pvm_utils")
df = compute_pvm_metrics(df)

# Total revenue this year
total_revenue_current = df['Revenue_Current_Year'].sum()

# Share
df['Share'] = df['Revenue_Current_Year'] / total_revenue_current * 100

# Color by YoY positive/negative
df['YoY_Positive'] = df['YoY_Change'] >= 0
df['Color'] = df['YoY_Positive'].apply(lambda x: 'green' if x else 'red')

logger.info("Создание Plotly 3D scatter")
fig = px.scatter_3d(
    df,
    x='Price_Effect',
    y='Volume_Effect',
    z='Mix_Effect',
    text='Product',
    color='Color',
    opacity=0.8,
    size='Share',
    size_max=30
)

fig.update_layout(
    scene=dict(
        xaxis_title='Price Effect (USD)',
        yaxis_title='Volume Effect (USD)',
        zaxis_title='Mix Effect (USD)',
        xaxis=dict(showspikes=False, zeroline=True, showline=True, mirror=True),
        yaxis=dict(showspikes=False, zeroline=True, showline=True, mirror=True),
        zaxis=dict(showspikes=False, zeroline=True, showline=True, mirror=True),
    ),
    title='PVM 3D Analysis',
    margin=dict(l=0, r=0, b=0, t=40)
)

logger.info("Создание Dash layout")
app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("PVM 3D Analysis Dashboard"),
    html.Div(f"Total Revenue Current Year: ${total_revenue_current:,.2f}", style={'margin': '10px 0'}),
    dcc.Graph(figure=fig)
])

if __name__ == '__main__':
    logger.info("Запускаем веб-сервер Dash на http://localhost:8050")
    app.run(debug=True, port=8050)
    logger.info("Веб-сервер Dash завершил работу")
