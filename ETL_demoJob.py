import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
import boto3
from pyspark.sql import DataFrame
from pyspark.sql.functions import *
 
## @params: [JOB_NAME]
args = getResolvedOptions(sys.argv, ['JOB_NAME'])
 
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)
 
## Code from here 

def __data_reader(file_path, file_format):
    """
    Create a PySpark DataFrame.

    Parameters:
        file_path: Input file path for Data ingestion
        file_format: Format of file

    Returns:
        DataFrame 
    """
    df = spark.read.format(file_format)\
    .options(inferSchema = True, header = True)\
    .load(file_path)
    return df
    
def add_audit_logs(df: DataFrame) -> DataFrame:
    """
    Adds audit columns to a PySpark DataFrame.

    Parameters:
        df: Input PySpark DataFrame

    Returns:
        DataFrame with audit columns
    """

    final_df = (
        df
        .withColumn("created_at", current_timestamp())
        .withColumn("updated_at", current_timestamp())
        .withColumn("created_date", current_date())
        .withColumn("created_by", lit("AWS_GLUE_ETL"))
        .withColumn("updated_by", lit("AWS_GLUE_ETL"))
        .withColumn("record_source", lit("AWS_S3"))
    )
    return final_df


def __data_writter__(df: DataFrame, dest_bucket, folder_name) -> DataFrame: 
    dest_path =  f"s3://{dest_bucket}/{folder_name}"
    df.write.format("parquet").mode("overwrite").save(dest_path)
    #print(dest_path) 
    

if __name__ == "__main__": 
    """
    
    """
    bucket_name = "amzn-kinesis-demo-gautashi"
    dest_bucket = "amzn-gluedemo-bckt"
    s3_client = boto3.client("s3") 
    response = s3_client.list_objects_v2(
        Bucket=bucket_name
        )
 
    for obj in response.get("Contents", []):
        s3_path = f"s3://{bucket_name}/{obj["Key"]}" 
        folder_name = obj["Key"].split(".")[0]
        #print(s3_path)
        df = __data_reader(s3_path, s3_path.split(".")[-1]) 
        final_df = add_audit_logs(df)
        print("Dataframe values printing") 
        __data_writter__(final_df,dest_bucket,folder_name)
        print(f"Printing final dataframe for {folder_name}")
        final_df.show()
        

job.commit() 