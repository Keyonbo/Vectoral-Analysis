from logger import LoggerFactory
import dash
from dash import dcc, html, dash_table
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from pvm_utils import compute_pvm_metrics

class PVMAnalyzer:
    def __init__(self, data_path):
        # Initialize logger
        self.logger = LoggerFactory.get_logger("PVMAnalyzer")
        self.logger.info("Initializing PVMAnalyzer")

        self.data_path = data_path
        self.df = None
        self.total_revenue_current = 0
        self.fig = None
        self.app = None

    def load_data(self):
        self.logger.info(f"Loading dataset from {self.data_path}")
        self.df = pd.read_csv(self.data_path)
        self.logger.info(f"Loaded {len(self.df)} records")

    def compute_metrics(self):
        self.logger.info("Computing PVM metrics")
        self.df = compute_pvm_metrics(self.df)

        # Calculate total revenue for current year
        self.total_revenue_current = self.df['Revenue_Current_Year'].sum()
        self.logger.info(f"Total revenue current year: ${self.total_revenue_current:,.2f}")

        # Calculate share for bubble size
        self.df['Share'] = self.df['Revenue_Current_Year'] / self.total_revenue_current * 100

        # Determine color based on YoY change
        self.df['YoY_Positive'] = self.df['YoY_Change'] >= 0
        self.df['Color'] = self.df['YoY_Positive'].apply(lambda x: 'green' if x else 'red')

    def create_figure(self):
        self.logger.info("Creating 3D scatter plot with direction vectors")

        # Основной scatter plot
        scatter = px.scatter_3d(
            self.df,
            x='Price_Effect',
            y='Volume_Effect',
            z='Mix_Effect',
            text='Product',
            color='Color',
            opacity=0.8,
            size='Share',
            size_max=30
        )

        fig = go.Figure(data=scatter.data)

        # Добавляем векторы от (0,0,0) до каждой точки
        for _, row in self.df.iterrows():
            fig.add_trace(go.Scatter3d(
                x=[0, row['Price_Effect']],
                y=[0, row['Volume_Effect']],
                z=[0, row['Mix_Effect']],
                mode='lines',
                line=dict(color='gray', width=2),
                showlegend=False
            ))

        # Layout настройки
        fig.update_layout(
            scene=dict(
                xaxis_title='Price Effect (USD)',
                yaxis_title='Volume Effect (USD)',
                zaxis_title='Mix Effect (USD)',
                xaxis=dict(showspikes=False, zeroline=True, showline=True, mirror=True),
                yaxis=dict(showspikes=False, zeroline=True, showline=True, mirror=True),
                zaxis=dict(showspikes=False, zeroline=True, showline=True, mirror=True),
            ),
            title='PVM 3D Analysis with Direction Vectors',
            margin=dict(l=0, r=0, b=0, t=40)
        )

        self.fig = fig

    def setup_dash(self):
        self.logger.info("Setting up Dash app layout")

        # Prepare summary table DataFrame
        summary_df = self.df[[
            'Product', 
            'Revenue_Previous_Year', 
            'Price_Effect', 
            'Volume_Effect', 
            'Mix_Effect', 
            'Revenue_Current_Year'
        ]].copy()

        summary_df.rename(columns={
            'Revenue_Previous_Year': 'Prior Revenue',  
            'Revenue_Current_Year': 'Actual Revenue'
        }, inplace=True)


        # Format numeric columns for pretty display
        for col in ['Prior Revenue', 'Price_Effect', 'Volume_Effect', 'Mix_Effect', 'Actual Revenue']:
            summary_df[col] = summary_df[col].apply(lambda x: f"${x:,.2f}")

        self.app = dash.Dash(__name__)
        self.app.layout = html.Div([
            html.H1("PVM 3D Analysis Dashboard"),
            html.Div(f"Total Revenue Current Year: ${self.total_revenue_current:,.2f}", style={'margin': '10px 0'}),

            dash_table.DataTable(
                columns=[{"name": i, "id": i} for i in summary_df.columns],
                data=summary_df.to_dict('records'),
                style_table={'overflowX': 'auto'},
                style_cell={'textAlign': 'center', 'padding': '5px'},
                style_header={'backgroundColor': 'lightgrey', 'fontWeight': 'bold'}
            ),

            html.Br(),

            dcc.Graph(figure=self.fig)
        ])

    def run(self):
        self.logger.info("Starting Dash server at http://localhost:8050")
        self.app.run(debug=True, port=8050)
        self.logger.info("Dash server stopped")
