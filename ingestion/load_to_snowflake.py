import snowflake.connector
import pandas as pd
import boto3
import os
from dotenv import load_dotenv
from snowflake.connector.pandas_tools import write_pandas

load_dotenv()

def read_from_s3():
    print("Reading from S3...")
    
    s3 = boto3.client(
        's3',
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        region_name=os.getenv("AWS_REGION")
    )
    
    s3.download_file(
        os.getenv("S3_BUCKET"),
        "raw/cms_readmissions.parquet",
        "/tmp/cms_readmissions.parquet"
    )
    
    df = pd.read_parquet("/tmp/cms_readmissions.parquet")
    print(f"Read {len(df)} records from S3")
    return df

def load_to_snowflake(df):
    print("Loading to Snowflake...")
    
    # Clean column names - replace spaces with underscores
    df.columns = [col.upper().replace(' ', '_').replace('/', '_') for col in df.columns]
    print(f"Columns: {df.columns.tolist()}")
    
    conn = snowflake.connector.connect(
        user=os.getenv("SF_USER"),
        password=os.getenv("SF_PASSWORD"),
        account=os.getenv("SF_ACCOUNT"),
        warehouse="COMPUTE_WH",
        database="hrrp_db",
        schema="raw"
    )
    
    success, nchunks, nrows, _ = write_pandas(conn, df, "CMS_READMISSIONS")
    print(f"Loaded {nrows} rows into Snowflake successfully!")
    conn.close()

if __name__ == "__main__":
    df = read_from_s3()
    load_to_snowflake(df)