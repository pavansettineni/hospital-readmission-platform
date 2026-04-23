import pandas as pd
import boto3
import os
from dotenv import load_dotenv

load_dotenv()

def fetch_cms_data():
    print("Fetching CMS data...")
    
    url = "https://data.cms.gov/provider-data/sites/default/files/resources/a171bc36c488d3e0dc33ec63abb469a6_1770163617/FY_2026_Hospital_Readmissions_Reduction_Program_Hospital.csv"
    
    df = pd.read_csv(url)
    print(f"Columns: {df.columns.tolist()}")
    print(f"Total records: {len(df)}")
    return df

def load_to_s3(df):
    print("Uploading to S3...")
    
    local_path = "/tmp/cms_readmissions.parquet"
    df.to_parquet(local_path, index=False)

    s3 = boto3.client(
        's3',
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        region_name=os.getenv("AWS_REGION")
    )

    s3.upload_file(local_path, os.getenv("S3_BUCKET"), "raw/cms_readmissions.parquet")
    print("Uploaded to S3 successfully!")

if __name__ == "__main__":
    df = fetch_cms_data()
    print(df.head())
    load_to_s3(df)