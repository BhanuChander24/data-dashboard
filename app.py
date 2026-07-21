from flask import Flask, request, render_template
import pandas as pd
import os
import json

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def home():
    return render_template('upload.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['datafile']

    if file.filename == '':
        return 'No file selected', 400

    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    if file.filename.endswith('.csv'):
        df = pd.read_csv(filepath)
    else:
        df = pd.read_excel(filepath)

    preview = df.head().to_html()
    summary = df.describe().to_html()

    # Group revenue by region for the chart
    chart_labels = []
    chart_values = []
    if 'region' in df.columns and 'revenue' in df.columns:
        grouped = df.groupby('region')['revenue'].sum()
        chart_labels = grouped.index.tolist()
        chart_values = grouped.values.tolist()

    return render_template(
        'results.html',
        filename=file.filename,
        preview=preview,
        summary=summary,
        chart_labels=json.dumps(chart_labels),
        chart_values=json.dumps(chart_values)
    )

if __name__ == '__main__':
    app.run(debug=True)