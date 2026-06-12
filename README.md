# 📊 Business Task & Issue Analytics System

A full-stack web application for **real-time task tracking, SLA compliance monitoring, data validation, and automated reporting** across business units — built with Python, Flask, PostgreSQL, and SQL.

---

## 🚀 Features

| Feature | Description |
|---|---|
| **Task Management** | Create, edit, delete, and filter tasks with priority, status, category, and assignee |
| **SLA Tracking** | Automatic SLA breach detection with real-time status badges |
| **Status Audit Log** | Immutable log of every status change per task |
| **Data Validation Pipeline** | 7 automated integrity checks per task record; targets 99%+ data integrity |
| **SQL Aggregation Reports** | Weekly summary, business unit performance, priority breakdown, SLA compliance |
| **Normalized Database** | 6 PostgreSQL tables in 3NF with proper foreign key relationships |

---

## 🗄️ Database Schema

```
business_units  ──┐
categories      ──┼──► tasks ──► status_logs
assignees       ──┘          └──► data_validations
```

**Tables:**
1. `business_units` – Departments / teams
2. `categories` – Task types (Bug, Feature, Support, etc.)
3. `assignees` – Team members
4. `tasks` – Core task records with SLA deadline and status
5. `status_logs` – Full audit trail of status changes
6. `data_validations` – Integrity check results per task

---

## ⚙️ Local Setup

### 1. Install PostgreSQL

**macOS:**
```bash
brew install postgresql@15
brew services start postgresql@15
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
```

**Windows:** Download from https://www.postgresql.org/download/windows/

### 2. Create the database

```bash
# Open PostgreSQL shell
psql -U postgres

# Run these commands:
CREATE USER taskuser WITH PASSWORD 'taskpass';
CREATE DATABASE task_analytics OWNER taskuser;
GRANT ALL PRIVILEGES ON DATABASE task_analytics TO taskuser;
\q
```

### 3. Clone and install

```bash
git clone https://github.com/YOUR_USERNAME/task-analytics.git
cd task-analytics

# Create virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 4. Configure environment

```bash
cp .env.example .env
# Edit .env if your DB credentials differ from defaults
```

### 5. Initialize database and seed data

```bash
# Create all tables
flask --app run db-init

# Load sample data (15 tasks across 5 business units)
python scripts/seed.py
```

### 6. Run the app

```bash
python run.py
```

Open **http://localhost:5000** in your browser.

---

## 📂 Project Structure

```
task_analytics/
├── app/
│   ├── __init__.py          # App factory
│   ├── config.py            # Configuration
│   ├── extensions.py        # SQLAlchemy instance
│   ├── models.py            # 6 database models
│   ├── validation.py        # Data validation pipeline
│   ├── reports.py           # SQL aggregation queries
│   ├── routes/
│   │   ├── dashboard.py     # Dashboard route
│   │   ├── tasks.py         # Task CRUD routes
│   │   └── reports.py       # Report routes
│   ├── templates/           # Jinja2 HTML templates
│   └── static/css/          # Stylesheet
├── scripts/
│   └── seed.py              # Sample data seeder
├── run.py                   # Entry point + CLI commands
├── requirements.txt
├── .env.example
└── .gitignore
```

---

## 📈 Reports Available

- **Weekly Summary** – Task counts by category and priority for the past 7 days
- **Business Unit Performance** – Completion rate and SLA breach count per team
- **Priority Breakdown** – Open/In-Progress/Resolved counts by priority level
- **SLA Compliance** – Overall compliance percentage across all tasks
- **Data Validation** – Integrity report listing any tasks that failed validation checks

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.11+, Flask 3.0 |
| ORM | SQLAlchemy 2.0 |
| Database | PostgreSQL 15 |
| Templating | Jinja2 |
| Frontend | HTML5, CSS3 (no frameworks) |

---

## 🧪 Data Validation Checks

Each task is validated against 7 rules:
1. Title is not blank
2. Priority is a valid value (Low / Medium / High / Critical)
3. Status is a valid value
4. SLA deadline is set
5. Business unit is linked
6. Category is linked
7. Resolved/Closed tasks have a `resolved_at` timestamp

---

## 📄 License

MIT License — free to use and modify.
