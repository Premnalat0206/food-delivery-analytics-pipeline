from pyspark.sql.functions import col
from src.logger import get_logger

logger = get_logger(__name__)

def validate_delivery_data(df):
    logger.info(f"Validating the data")

    invalid_condition = (
                          (col("order_amount") <= 0) |
                          (col("delivery_time_minutes").isNull())
                        )
    
    invalid_orders_df = df.filter(invalid_condition)
    valid_orders_df = df.filter(~invalid_condition)
     
    logger.info(f"Validation completed ")
    logger.info(f"Count of Valid data : {(valid_orders_df).count()}")
    logger.info(f"Count of invalid order: {(invalid_orders_df).count()}")
    return valid_orders_df,invalid_orders_df