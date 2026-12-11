from flask import Flask, jsonify, request
from flask_cors import CORS
import pandas as pd
from ai_forecast import predict_weekly_sales

app = Flask(__name__)
CORS(app)

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'service': 'Smart Supermarket API'})

@app.route('/api/forecast', methods=['POST'])
def forecast():
    payload = request.get_json(silent=True) or {}
    history = payload.get('history', [
        {'week_index': 1, 'total_sales': 122000, 'promo_flag': 0, 'holiday_flag': 0},
        {'week_index': 2, 'total_sales': 128500, 'promo_flag': 0, 'holiday_flag': 0},
        {'week_index': 3, 'total_sales': 134000, 'promo_flag': 1, 'holiday_flag': 0},
        {'week_index': 4, 'total_sales': 131200, 'promo_flag': 0, 'holiday_flag': 0},
        {'week_index': 5, 'total_sales': 142000, 'promo_flag': 1, 'holiday_flag': 0},
        {'week_index': 6, 'total_sales': 148500, 'promo_flag': 0, 'holiday_flag': 1},
    ])
    df = pd.DataFrame(history)
    result = predict_weekly_sales(df)
    return jsonify({'mode': 'ml_model', **result})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
