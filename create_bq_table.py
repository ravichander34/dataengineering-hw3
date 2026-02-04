from google.cloud import bigquery
from google.oauth2 import service_account
from google.api_core.exceptions import Conflict

# CONFIG
PROJECT_ID = "my-gcp-project"
DATASET_ID = "nyc_taxi"
TABLE_ID = "yellow_taxi_trips_2024"
BUCKET_URI = "gs://gcp-bucket/yellow_tripdata_2024-*.parquet"
SERVICE_ACCOUNT_FILE = "gcs.json"


# AUTHENTICATION
credentials = service_account.Credentials.from_service_account_file(
    SERVICE_ACCOUNT_FILE
)

client = bigquery.Client(
    credentials=credentials,
    project=PROJECT_ID
)

# CREATE DATASET (IF NOT EXISTS)
dataset_ref = bigquery.Dataset(f"{PROJECT_ID}.{DATASET_ID}")

try:
    client.create_dataset(dataset_ref)
    print(f"Created dataset {DATASET_ID}")
except Conflict:
    print(f"Dataset {DATASET_ID} already exists")

# LOAD PARQUET FILES FROM GCS
table_ref = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"

job_config = bigquery.LoadJobConfig(
    source_format=bigquery.SourceFormat.PARQUET,
    autodetect=True,
    write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE
)

load_job = client.load_table_from_uri(
    BUCKET_URI,
    table_ref,
    job_config=job_config
)

print("Starting BigQuery load job...")
load_job.result()  # Wait for completion

print(f"Loaded data into {table_ref}")


table = client.get_table(table_ref)
print(f"Rows loaded: {table.num_rows}")
print("Schema:")
for field in table.schema:
    print(f" - {field.name}: {field.field_type}")