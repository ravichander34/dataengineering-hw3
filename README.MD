
Understanding BigQuery 

OLTP - Online Transaction Processing

OLAP - Online Analytics Processing 

BigQuery - Datasets

Partinoning - columns
Clustering  

Differences and advantages

Best practises of BigQuery 

Create table in BigQuery from the GCS bucket data 

1 . What is count of records for the 2024 Yellow Taxi Data?
 Ans : 20,332,093

2. Write a query to count the distinct number of PULocationIDs for the entire dataset on both the tables.

select distinct(PULocationID) from `nyc_taxi.yellow_taxi_trips_2024`;

262

What is the estimated amount of data that will be read when this query is executed on the External Table and the Table?

Ans : 155MB 

3. Understanding columnar storage 

Ans : when 2 columns more data needs to be scanned 
BigQuery is a columnar database, and it only scans the specific columns requested in the query. Querying two columns (PULocationID, DOLocationID) requires reading more data than querying one column (PULocationID), leading to a higher estimated number of bytes processed.

4. How many records have a fare_amount of 0?

SELECT count(*) from `nyc_taxi.yellow_taxi_trips_2024` where fare_amount = 0;

Ans : 8333

5. What is the best strategy to make an optimized table in Big Query if your query will always filter based on tpep_dropoff_datetime and order the results by VendorID (Create a new table with this strategy)

Ans : Partition by tpep_dropoff_datetime and Cluster on VendorID

6. Differnce b/w partitioned and non-partitioned scan 

Ans : 310.24 MB for non-partitioned table and 26.84 MB for the partitioned table

7. Where is the data stored in the External Table you created?

GCP Bucket 

8. It is best practice in Big Query to always cluster your data:

false - because depends on the query and storage data, columns 

9. SELECT count(*) from `nyc_taxi.yellow_taxi_trips_2024` 

It is showing 0 Bs , as it is from the metadata not depend on the columns data 
it is fast and no scanning of records is required.