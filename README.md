# Data Dashboard App

A web app built with Flask and pandas that lets users upload CSV/Excel files and instantly see summary statistics and interactive charts.

## Features
- Upload CSV or Excel files
- Auto-generated data preview and summary statistics
- Interactive bar chart visualization (Chart.js)

## Tech Stack
- **Backend:** Python, Flask
- **Data processing:** pandas
- **Frontend:** HTML, Chart.js
- **Database (coming soon):** SQL

## How to run locally
```bash
git clone <your-repo-url>
cd dashboard-app
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Then visit `http://127.0.0.1:5000`

## Roadmap
- [ ] SQL database to persist uploaded data
- [ ] User accounts
- [ ] Custom chart builder
- [ ] Export reports