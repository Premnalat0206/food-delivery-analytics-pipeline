from pyspark.sql import SparkSession
from pyspark.sql.types import *
from src.logger import *
from src.utils import *
from config.config import *

logger = get_logger(__name__)

def create_spark_session():
    spark = SparkSession.builder\
                        .appName(APP_NAME)\
                        .getOrCreate()
    
    logger.info(f"Spark Session Created Successfully")
    return spark

def get_deliverySchema():

    schema = StructType([

        StructField("order_id", IntegerType(), True),

        StructField("customer_id", StringType(), True),

        StructField("restaurant_id", StringType(), True),

        StructField("delivery_agent_id", StringType(), True),

        StructField("city", StringType(), True),

        StructField("order_amount", IntegerType(), True),

        StructField("delivery_time_minutes", IntegerType(), True),

        StructField("order_date", StringType(), True)

    ])

    return schema

def read_delivery_data(spark,path,logger):

    if not check_path_exists(path,logger):
        raise FileNotFoundError(
            f"Input file not found: {path}"
        )
    
    schema = get_deliverySchema()

    df = spark.read\
              .format("csv")\
              .option("header", True)\
              .schema(schema)\
              .load(path)
    

    logger.info(f"Data read successfully from: {path}")

    return df

 