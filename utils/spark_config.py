import yaml
from pyspark.sql import SparkSession

def load_spark_config(path="../config/spark_config.yaml"):
    """Load Spark configuration from YAML file."""
    with open(path, "r") as f:
        config = yaml.safe_load(f)["spark"]
    return config

def create_spark_session():
    """Initialize SparkSession using YAML configuration."""
    conf = load_spark_config()

    spark = (
        SparkSession.builder
        .appName(conf["app_name"])
        .master(conf["master"])
        .config("spark.submit.deployMode",conf["deployMode"])
        .config("spark.executor.memory", conf["executor_memory"])
        .config("spark.driver.memory", conf["driver_memory"])
        .config("spark.executor.cores", conf["executor_cores"])
        .config("spark.sql.shuffle.partitions", conf["shuffle_partitions"])
        .config("spark.hadoop.fs.defaultFS", conf["hdfs_default_fs"])
        .getOrCreate()
    )

    print("✅ SparkSession initialized successfully on", conf["master"])
    return spark
