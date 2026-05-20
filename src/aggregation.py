from pyspark.sql.functions import (
    col,
    sum,
    count

)
# TASK 1 — CITY-LEVEL REVENUE
from src.logger import get_logger

logger = get_logger(__name__)

def city_level_revenue(df):
    revenue_df = df.groupBy(col("city"))\
                .agg(sum("order_amount").alias("city_level_revenue"))
    
    logger.info(f"City level revenue generated successfully")
    return revenue_df


# TASK 2 — TOP DELIVERY AGENTS
def top_delivery_agents(df):

    top_agents_df = (
        df.groupBy(col("delivery_agent_id"))
        .agg(
            count("order_id").alias("total_deliveries")
        )
        .orderBy(
            col("total_deliveries").desc()
        )
        .limit(5)
    )

    logger.info(
        "Top delivery agents data generated successfully"
    )

    return top_agents_df