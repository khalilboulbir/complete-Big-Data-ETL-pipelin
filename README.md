# 🚀 Khalil_boulbir — Big Data ETL Pipeline with Hadoop, Spark, and PostgreSQL

## 🧠 Project Overview

This project demonstrates a **complete Big Data ETL pipeline** built on top of a distributed **Hadoop cluster** and **Apache Spark**.  
The main goal is to process raw CSV data, perform feature engineering using PySpark, and store the results both in **HDFS (as Parquet files)** and in a **PostgreSQL data warehouse** for analytics.

---

## ⚙️ Architecture

The project runs on a **3-node Hadoop cluster**:
- **1 Master Node** — NameNode + YARN ResourceManager  
- **2 Worker Nodes** — DataNodes + NodeManagers  

Spark is deployed on YARN to manage cluster resources efficiently.  
The pipeline reads CSV files from local storage or HDFS, processes them with PySpark, and writes the transformed data to:
- **HDFS** in Parquet format for scalable storage  
- **PostgreSQL** for downstream analytics and reporting  

---

## 📊 ETL Workflow

1. **Extract** — Load raw CSV files from HDFS or local filesystem.  
2. **Transform** — Clean and enrich data using PySpark transformations.  
3. **Load** — Write the final output to HDFS (Parquet) and PostgreSQL.

---

## 🧩 Technologies Used

| Component | Technology |
|------------|-------------|
| Cluster Framework | Hadoop 3.3.2 |
| Computation Engine | Apache Spark 3.3.2 (on YARN) |
| Programming | PySpark, Python |
| Storage | HDFS, Parquet |
| Data Warehouse | PostgreSQL |
| Configuration | YAML |
| Environment | Ubuntu Linux |

---

## 🗂️ Project Structure

```
Khalil_boulbir/
│
├── config/
│   ├── spark_config.yaml
│   ├── hadoop_config.yaml
│   └── database_config.yaml
│
├── data/
│   ├── input/csv_files/
│   └── output/parquet/
│
├── src/utils/
│   ├── spark_config.py
│   ├── hdfs_utils.py
│   └── postgres_utils.py
│
├── notebooks/
│   ├── etl_pipeline.ipynb
│   └── feature_engineering.ipynb
│
├── architecture_diagram.png
└── README.md
```

---

## 🔥 Example Pipeline Code

```python
from utils.spark_config import create_spark_session
from utils.postgres_utils import get_postgres_connection

spark = create_spark_session()

# Read CSV input
df = spark.read.csv("hdfs://namenode:9000/input/csv_files/", header=True, inferSchema=True)

# Feature engineering
cleaned_df = df.dropDuplicates().filter(df["value"].isNotNull())

# Write to HDFS (Parquet)
cleaned_df.write.mode("overwrite").parquet("hdfs://namenode:9000/output/cleaned_data/")

# Write to PostgreSQL
cleaned_df.write.format("jdbc")     .option("url", "jdbc:postgresql://localhost:5433/datawarehouse")     .option("user", "postgres")     .option("password", "2024")     .option("dbtable", "cleaned_data")     .mode("overwrite")     .save()
```

---

## 🧭 Future Improvements

- Integrate **Airflow** for automated ETL scheduling  
- Add **Kafka** for real-time ingestion  
- Implement **data validation** and **logging** modules  

---

## 🧑‍💻 Author

**Khalil Boulbir**  
[GitHub Profile](https://github.com/khalil-boulbir)

