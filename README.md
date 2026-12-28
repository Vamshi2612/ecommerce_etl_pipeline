# ecommerce_etl_pipeline
# E-Commerce End-to-End ETL Data Engineering Pipeline

An end-to-end E-Commerce Data Engineering project that extracts product data from a REST API, transforms and validates it using Python and Pandas, and loads it into PostgreSQL.

The pipeline is containerized using Docker and integrated with GitHub Actions for automated testing and Docker image building and publishing.

## Project Overview

This project demonstrates how raw e-commerce data can be processed through an automated ETL workflow and stored in a relational database for downstream analytics.

**Key objectives:**

- Build an automated ETL pipeline using Python.
- Extract data from REST APIs.
- Perform data cleaning and transformation using Pandas.
- Implement data quality validation.
- Load structured data into PostgreSQL.
- Implement incremental loading using PostgreSQL UPSERT.
- Containerize the application using Docker.
- Automate testing and image publishing using GitHub Actions.

## Architecture

```text
             Fake Store REST API
                      |
                      v
              DATA EXTRACTION
                 (Python)
                      |
                      v
                products.json
                      |
                      v
              DATA TRANSFORMATION
                  (Pandas)
                      |
                      v
           Data Cleaning & Validation
                      |
                      v
             transformed_products.csv
                      |
                      v
                DATA LOADING
                (SQLAlchemy)
                      |
                      v
                PostgreSQL
                      |
                      v
                SQL Analytics


        CI/CD: GitHub Actions
        Testing: Pytest
        Containerization: Docker
```

## Technology Stack

| Technology     | Purpose                    |
| -------------- | -------------------------- |
| Python 3.13    | ETL development            |
| Requests       | REST API integration       |
| Pandas         | Data transformation        |
| NumPy          | Data processing dependency |
| PostgreSQL     | Relational database        |
| SQLAlchemy     | Database connectivity      |
| Psycopg2       | PostgreSQL driver          |
| Pytest         | Automated testing          |
| Docker         | Containerization           |
| Docker Compose | Container orchestration    |
| GitHub Actions | CI/CD automation           |
| Git & GitHub   | Version control            |

## ETL Pipeline Implementation

### 1. Extract

Source: Fake Store REST API

- Fetch product information using HTTP GET requests.
- Handle API request errors and timeouts.
- Convert API responses into Python objects.
- Store extracted records in JSON format.

Output: `data/products.json`

### 2. Transform

Using Pandas:

- Convert JSON records into a DataFrame.
- Remove duplicate product IDs.
- Handle missing values.
- Convert prices into numeric format.
- Remove invalid and negative prices.
- Standardize product titles and categories.
- Extract nested rating information.
- Add processing timestamps.

Output: `data/transformed_products.csv`

### 3. Load

Using SQLAlchemy and PostgreSQL:

- Establish database connections using environment variables.
- Create the destination products table.
- Load transformed data into a staging table.
- Implement UPSERT using PostgreSQL `ON CONFLICT`.
- Update existing records and insert new records.

### 4. SQL Analytics

Implemented SQL queries for:

- Total product count.
- Average product price.
- Category-wise product distribution.
- Top five expensive products.
- Highest-rated products.
- Category-wise average pricing.
- Low-rated products.

### 5. Data Quality Testing

Implemented automated tests using Pytest to validate:

- Missing values.
- Duplicate product IDs.
- Negative prices.
- Product ID validity.
- Price data types.
- Expected product counts.

### 6. Automation

The pipeline is scheduled using Windows Task Scheduler to execute automatically every day at 7:10 PM.

### 7. Docker Containerization

The application is containerized using Docker.

Docker Compose manages:

- Python ETL application.
- PostgreSQL database.
- Persistent database storage.
- Database health checks.
- Service dependencies.

### 8. CI/CD Pipeline

GitHub Actions automates the project workflow.

The configured workflow builds and publishes the Docker image to Docker Hub.

## Project Structure

```text
ecommerce_etl_pipeline/
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml
│
├── data/
│   ├── products.json
│   └── transformed_products.csv
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── monitor.py
│
├── tests/
│   └── test_transform.py
│
├── sql/
│   └── analysis.sql
│
├── Dockerfile
├── compose.yaml
├── .dockerignore
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## Installation and Execution

### Prerequisites

- Python 3.13+
- Docker Desktop
- Git
- PostgreSQL (optional for local execution)

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ecommerce_etl_pipeline
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example`.

Configure your PostgreSQL credentials and database connection details.

Never commit actual credentials to GitHub.

### 5. Execute the ETL pipeline

```bash
python main.py
```

### 6. Run automated tests

```bash
python -m pytest -v
```

### 7. Run using Docker

Build the Docker image:

```bash
docker compose build
```

Start PostgreSQL:

```bash
docker compose up -d db
```

Execute the ETL pipeline:

```bash
docker compose run --rm etl
```

## Database Verification

Connect to PostgreSQL and execute:

```sql
-- Total products
SELECT COUNT(*)
FROM products;

-- Category-wise distribution
SELECT category, COUNT(*)
FROM products
GROUP BY category;

-- Top five expensive products
SELECT title, price
FROM products
ORDER BY price DESC
LIMIT 5;
```

## Engineering Concepts Demonstrated

- REST API integration.
- ETL pipeline development.
- Data cleaning and validation.
- Relational database design.
- SQL aggregation and analytical queries.
- Incremental loading and UPSERT.
- Exception handling and logging.
- Environment-based configuration.
- Automated testing.
- Docker containerization.
- CI/CD automation.
- Database persistence.

## Future Enhancements

- Implement Apache Airflow for advanced workflow orchestration.
- Add cloud deployment using AWS or Azure.
- Implement retry mechanisms for API failures.
- Add data lineage and pipeline execution metrics.
- Develop a Power BI dashboard for business analytics.
- Introduce incremental extraction using timestamps when supported by the source API.

## Author

**Chinthanuri Vamshi Krishna**

B.Tech – Information Technology | 2026 Graduate

**Technical Interests:** Data Engineering | Python | SQL | PostgreSQL | ETL | AI/ML

- GitHub: [https://github.com/Vamshi2612](https://github.com/Vamshi2612)
- LinkedIn: [https://www.linkedin.com/in/chinthanuri-vamshi-krishna-900457280/](https://www.linkedin.com/in/chinthanuri-vamshi-krishna-900457280/)

---

*Built as a hands-on Data Engineering project to demonstrate practical ETL development, database integration, automated testing, containerization and CI/CD workflows.*
