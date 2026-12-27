
# Intelligent Maintenance Agent

## 1. Project Overview

The Intelligent Maintenance Agent is an AI-powered application that analyzes industrial maintenance complaints, identifies the type of issue, assigns its priority, and stores the results.

The application uses Google's Gemini AI for classification, Pydantic for response validation, JSON for structured output, and SQLite for persistent data storage.

## 2. Features

- Accepts maintenance complaints in natural language.
- Classifies complaints into Electrical, Mechanical, Sensor, or Unknown.
- Assigns Low, Medium, or High priority.
- Uses Gemini AI for intelligent classification.
- Validates AI responses using Pydantic.
- Generates structured JSON output.
- Saves JSON output to a file.
- Stores complaint records in SQLite.
- Handles temporary API failures using retry logic.

## 3. Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- Pydantic
- SQLite
- JSON
- Python Dotenv

## 4. Project Structure

```text
Task-1-Intelligent-Maintenance-Agent/
│
├── main.py
├── classifier.py
├── database.py
├── models.py
├── prompt.py
├── view_database.py
├── requirements.txt
├── README.md
├── .env
│
├── database/
│   └── maintenance.db
│
└── outputs/
    └── sample_output.json
```

## 5. Setup Instructions

### Step 1: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Configure Gemini API key

Create a `.env` file in the project folder:

```env
GEMINI_API_KEY=your_api_key_here
```

### Step 3: Run the application

```bash
python main.py
```

Enter a maintenance complaint when prompted.

### Step 4: View stored complaints

```bash
python view_database.py
```

## 6. Sample Input

```text
Motor wiring is damaged
```

## 7. Sample Output

```json
{
    "complaint": "Motor wiring is damaged",
    "category": "Electrical",
    "priority": "High",
    "created_at": "2026-12-27T17:30:00"
}
```

The timestamp above is illustrative.

## 8. Database Design

Database: `maintenance.db`

Table: `maintenance_complaints`

| Column | Data Type | Description |
|---|---|---|
| id | INTEGER | Unique complaint ID |
| complaint | TEXT | Original complaint |
| category | TEXT | Classified issue category |
| priority | TEXT | Assigned priority |
| created_at | TEXT | Complaint creation timestamp |

## 9. Error Handling

- Empty complaint validation.
- Gemini API failure handling.
- Retry mechanism for temporary API failures.
- Pydantic response validation.
- Database error handling.
- JSON file writing error handling.

## 10. Future Improvements

- Add a web-based user interface.
- Implement complaint history and filtering.
- Add role-based access control.
- Introduce rule-based priority verification.
- Support additional industrial equipment categories.
- Add monitoring and analytics dashboards.
