import pandas as pd

def compute_pvm_metrics(df):
    # YoY Change
    df['YoY_Change'] = df['Revenue_Current_Year'] - df['Revenue_Previous_Year']

    # Average price last year
    df['Avg_Price_Last_Year'] = df['Revenue_Previous_Year'] / df['Pieces_Previous_Year']

    # Price effect
    df['Price_Effect'] = df['Avg_Price_Change_Pct'] * df['Revenue_Previous_Year'] / 100

    # Volume effect
    df['Volume_Effect'] = (df['Pieces_Current_Year'] - df['Pieces_Previous_Year']) * df['Avg_Price_Last_Year']

    # Mix effect
    df['Mix_Effect'] = df['YoY_Change'] - (df['Price_Effect'] + df['Volume_Effect'])

    return df
