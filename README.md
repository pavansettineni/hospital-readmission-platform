# Hospital Readmission Risk Intelligence Platform

A production-style analytics pipeline built to help hospitals understand and reduce their CMS penalty exposure under the Hospital Readmissions Reduction Program (HRRP).

## Background

Under the HRRP, CMS reduces Medicare payments to hospitals with excess 30-day readmission rates — penalties can reach up to 3% of all Medicare payments. This project ingests publicly available CMS hospital performance data, models it into a risk-scoring system, and surfaces actionable insights through a Tableau dashboard.

## Pipeline

CMS API → AWS S3 → Snowflake → dbt → Airflow → Tableau

## Stack

- Python — data ingestion and S3 upload
- AWS S3 — raw data storage
- Snowflake — data warehouse (raw, staging, marts)
- dbt — data modeling and quality testing
- Apache Airflow — pipeline orchestration
- Tableau Public — dashboard and visualization

## Dashboard

[View Dashboard](https://public.tableau.com/app/profile/pavan.settineni/viz/HospitalReadmissionRiskIntelligencePlatform/Dashboard1)

## Results

- 18,330 hospital readmission records ingested from CMS HRRP dataset
- 3,055 unique hospitals classified into HIGH / MEDIUM / LOW risk tiers
- Estimated CMS penalty exposure up to $3.5M per hospital identified
- 8/8 dbt data quality tests passing across staging and mart models
- Weekly Airflow DAG automating full pipeline end to end

## How to Run

1. Clone the repo
2. Add AWS and Snowflake credentials to `.env`
3. `python ingestion/fetch_cms_data.py`
4. `python ingestion/load_to_snowflake.py`
5. `dbt run && dbt test`
6. `airflow dags trigger hrrp_readmission_pipeline`