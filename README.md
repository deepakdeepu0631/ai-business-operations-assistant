## 🌐 Live Demo

**Try BizAI here:** https://bizai-business-assistant.onrender.com
# AI Business Operations Assistant

An AI-powered business analytics platform built with Python, FastAPI, Pandas, and Google Gemini.

Upload business sales data in CSV or Excel format and get instant insights into sales, expenses, profits, product performance, and business health.

## Features

- CSV and Excel (.xlsx) file uploads
- Automatic sales and expense analysis
- Profit and profit margin calculations
- Product performance analysis
- Interactive business dashboard
- AI-powered business assistant using Google Gemini
- AI-generated business reports
- Downloadable PDF reports
- Data validation and duplicate record handling

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API |
| Pandas | Data analysis |
| Google Gemini | AI integration |
| HTML | Frontend structure |
| CSS | Dashboard styling |
| JavaScript | Frontend functionality |
| Chart.js | Data visualization |
| ReportLab | PDF generation |

## Project Structure

```text
ai-business-platform/
├── app/
│   ├── main.py
│   ├── services/
│   │   ├── data_analyzer.py
│   │   └── gemini_service.py
│   ├── static/
│   │   ├── script.js
│   │   └── style.css
│   └── templates/
│       └── index.html
├── uploads/
├── requirements.txt
├── sample_sales.csv
├── sample_sales.xlsx
├── .gitignore
└── README.md
```

## Installation


## Application Screenshots

### Business Dashboard
![BizAI Dashboard](screenshots/dashboard.png)

### Detailed Analytics
![BizAI Analytics](screenshots/analytics.png)

### AI Business Assistant
![BizAI Assistant](screenshots/assistant.png)

### Business Reports
![BizAI Reports](screenshots/reports.png)### 1. Clone the repository

```bash
git clone https://github.com/deepakdeepu0631/ai-business-operations-assistant.git
cd ai-business-operations-assistant
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never upload your API key to GitHub.

### 5. Run the application

```bash
uvicorn app.main:app --reload
```

Open your browser:

http://127.0.0.1:8000

## Sample Data

The repository includes sample CSV and Excel datasets for testing the analytics dashboard.

## Future Improvements

- User authentication
- Database integration
- Cloud deployment
- Advanced business forecasting
- Multi-business support

## Author

**Deepak HL**

B.Tech Computer Science Engineering

GitHub: [deepakdeepu0631](https://github.com/deepakdeepu0631)

---

*Built as a Python and AI-powered business analytics project.*

