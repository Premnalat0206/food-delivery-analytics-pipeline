from pyspark.sql.functions import(
    col,
    initcap,
    lower

)
from config.config import PROCESS_DATE
from src.logger import get_logger

logger = get_logger(__name__)

def standardize_city_name(df):
    
    transformed_df = df.withColumn(
        "city",initcap(lower(col("city")))
    )

    logger.info("Successfully standardizing city name")

    return transformed_df

def remove_duplicates(df):

    drop_duplicates_df = df.dropDuplicates(["order_id"])

    logger.info("Successfully remove duplicate records")

    return drop_duplicates_df

def filter_incremental_data(df):

    filtered_df = df.filter(
        col("order_date") == PROCESS_DATE
    )

    logger.info(
        f"Incremental filtering applied for process date: {PROCESS_DATE}"
    )

    return filtered_df