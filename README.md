# API to PostgreSQL ETL Pipeline

## 📌 Project Overview
This project demonstrates a **full ETL (Extract, Transform, Load) pipeline** that fetches data from an API, processes it, and loads it into a PostgreSQL database.  
It showcases skills in **data engineering, Python programming, and database management**, making it ideal for resumes or portfolios.

---

## 🛠️ Tech Stack
- **Language:** Python 3.x
- **Database:** PostgreSQL
- **Libraries/Tools:** requests, psycopg2, pandas
- **Version Control:** Git & GitHub
- **OS:** Windows 

---

## ⚡ Features
- Fetches real-time data from a REST API
- Cleans and transforms data
- Loads processed data into PostgreSQL tables
- Modular and reusable Python scripts
- Easy to extend for additional APIs or databases

---

## 🔄 ETL Pipeline Flow


- **Extract:** Pulls data from API endpoints
- **Transform:** Cleans, validates, and reshapes data
- **Load:** Inserts into PostgreSQL tables with proper schema

---

## 💻 Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/API-to-PostgreSQL-ETL.git
cd API-to-PostgreSQL-ETL

       +-----------------+
       |   API Source    |
       +--------+--------+
                |
                v
       +--------+--------+
       |    Extract       |
       | (Python requests)|
       +--------+--------+
                |
                v
       +--------+--------+
       |   Transform      |
       |  (pandas, clean)|
       +--------+--------+
                |
                v
       +--------+--------+
       |      Load        |
       |  (PostgreSQL)    |
       +-----------------+
### 2. Install Dependencies
pip install -r requirements.txt

### 3. Configure PostgreSQL
- Create a database and user
- Update `config.py` with your database credentials

### 4. Run ETL
python etl_pipeline.py

### Future Extensions
- Schedule ETL with Airflow / Cron jobs
- Integrate multiple APIs
- Add logging & error handling
- Connect with BI tools like Tableau or Power BI
