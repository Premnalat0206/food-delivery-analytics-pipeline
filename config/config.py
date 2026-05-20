import os

# Base Project Directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Raw Data Paths
RAW_DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "delivery_orders.csv"
)

# Processed Data Paths
PROCESSED_DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "processed"
)

# Archive Path
ARCHIVE_PATH = os.path.join(
    BASE_DIR,
    "data",
    "archive"
)

# Bad Records Path
BAD_RECORDS_PATH = os.path.join(
    BASE_DIR,
    "data",
    "bad_records"
)

# Output Paths
TOP_AGENTS_OUTPUT = os.path.join(
    BASE_DIR,
    "output",
    "top_agents"
)

CITY_REVENUE_OUTPUT = os.path.join(
    BASE_DIR,
    "output",
    "restaurant_revenue"
)

CITY_SUMMARY_OUTPUT = os.path.join(
    BASE_DIR,
    "output",
    "city_summary"
)

INVALID_RECORDS_OUTPUT = os.path.join(
    BASE_DIR,
    "output",
    "invalid_records"
)

# Logs Path
LOG_PATH = os.path.join(
    BASE_DIR,
    "logs",
    "pipeline.log"
)

# Incremental Processing Date
PROCESS_DATE = "2025-05-02"

# Spark App Name
APP_NAME = "FoodDeliveryAnalyticsPipeline"

# Partition Column
PARTITION_COLUMN = "city"