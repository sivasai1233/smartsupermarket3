import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor

def predict_weekly_sales(sales_df: pd.DataFrame) -> dict:
    """
    Train a RandomForestRegressor on historical weekly sales
    and predict the next 4 weeks of revenue.
    Expected columns: ['week_index', 'total_sales', 'promo_flag', 'holiday_flag']
    """
    X = sales_df[['week_index', 'promo_flag', 'holiday_flag']]
    y = sales_df['total_sales']

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)

    last_week = int(sales_df['week_index'].max())
    future_X = pd.DataFrame({
        'week_index': [last_week + i for i in range(1, 5)],
        'promo_flag': [0, 1, 0, 1],
        'holiday_flag': [0, 0, 0, 1]
    })
    preds = model.predict(future_X)
    return {
        'next_week_sales': round(float(preds[0]), 2),
        'four_week_forecast': [round(float(v), 2) for v in preds]
    }
