from src.logger import get_logger
from src.ingestion import (
    create_spark_session,
    read_delivery_data
)

from src.validation import validate_delivery_data

from src.transformation import (
    standardize_city_name,
    remove_duplicates,
    filter_incremental_data
)

from src.aggregation import (
    top_delivery_agents,
    city_level_revenue
)

from src.utils import create_directory

from config.config import (
    RAW_DATA_PATH,
    TOP_AGENTS_OUTPUT,
    CITY_REVENUE_OUTPUT,
    INVALID_RECORDS_OUTPUT
)


def main():

    logger = get_logger(__name__)

    try:

        logger.info("Pipeline started")

        # STEP 1 — CREATE SPARK SESSION

        spark = create_spark_session()

        logger.info("Spark session created successfully")


        # STEP 2 — READ RAW DATA

        orders_df = read_delivery_data(
            spark,
            RAW_DATA_PATH,
            logger
        )

        logger.info("Raw data read successfully")


        # STEP 3 — VALIDATE DATA

        valid_orders_df, invalid_orders_df = (
            validate_delivery_data(orders_df)
        )

        logger.info(
            "Valid and invalid data separated successfully"
        )


        # STEP 4 — APPLY TRANSFORMATIONS

        transformed_df = filter_incremental_data(
            valid_orders_df
        )

        logger.info("Incremental filtering completed")


        deduplicated_df = remove_duplicates(
            transformed_df
        )

        logger.info("Duplicate records removed successfully")


        standardized_df = standardize_city_name(
            deduplicated_df
        )

        logger.info("Data cleaned successfully")


        # STEP 5 — RUN AGGREGATIONS

        city_revenue_df = city_level_revenue(
            standardized_df
        )

        logger.info("City level revenue generated")


        top_agents_df = top_delivery_agents(
            standardized_df
        )

        logger.info(
            "Top delivery agents data generated"
        )


        # STEP 6 — CREATE OUTPUT DIRECTORY

        create_directory("output", logger)


        # STEP 7 — PRINT OUTPUTS

        print("\n===== INVALID ORDERS =====")

        invalid_orders_df.show(truncate=False)


        print("\n===== CITY LEVEL REVENUE =====")

        city_revenue_df.show(truncate=False)


        print("\n===== TOP DELIVERY AGENTS =====")

        top_agents_df.show(truncate=False)


        # STEP 8 — WRITE PARQUET OUTPUTS

        standardized_df.write \
            .mode("overwrite") \
            .parquet("output/clean_orders")


        invalid_orders_df.write \
            .mode("overwrite") \
            .parquet(INVALID_RECORDS_OUTPUT)


        city_revenue_df.write \
            .mode("overwrite") \
            .parquet(CITY_REVENUE_OUTPUT)


        top_agents_df.write \
            .mode("overwrite") \
            .parquet(TOP_AGENTS_OUTPUT)


        logger.info(
            "All parquet outputs written successfully"
        )


        # STEP 9 — STOP SPARK SESSION

        spark.stop()

        logger.info(
            "Spark session stopped successfully"
        )


        # STEP 10 — PIPELINE COMPLETED

        logger.info(
            "Pipeline completed successfully"
        )

    except Exception as e:

        logger.error(f"Pipeline failed: {e}")

        raise


if __name__ == "__main__":

    main()