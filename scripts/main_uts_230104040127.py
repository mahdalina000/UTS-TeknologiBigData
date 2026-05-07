import findspark
findspark.init("/opt/spark")
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, rand, current_timestamp, hour, window
import time
import os

# 1. Inisialisasi Spark Session
spark = SparkSession.builder \
    .appName("SmartCampusAttendance_230104040127") \
    .getOrCreate()

# 2. Path Absolute untuk Output (Wajib sesuai soal UTS)
base_output = "/home/mahdalina/bigdata-project/uts-tbg-230104040127/output"

print("Starting Data Ingestion: Smart Campus Attendance (Ganjil)...")

try:
    while True:
        # a. Simulasi Data Gedung
        data = [
            ("Fakultas Sains dan Teknologi",), 
            ("Perpustakaan",), 
            ("Auditorium",)
        ]
        df = spark.createDataFrame(data, ["building"])
        
        # b. Generate Field: attendance_count (20-300), timestamp, hour
        df_final = df.withColumn("attendance_count", (rand() * (300-20) + 20).cast("int")) \
                     .withColumn("timestamp", current_timestamp()) \
                     .withColumn("hour", hour(current_timestamp()))

        # c. Spark Transformation (Sesuai Soal)
        # 1. Total mahasiswa per gedung
        attendance_total = df_final.groupBy("building").sum("attendance_count")
        
        # 2. Tren kehadiran per 15 menit
        attendance_time = df_final.groupBy(
            window(col("timestamp"), "15 minutes"), "building"
        ).sum("attendance_count")

        # d. Simpan ke Parquet (Wajib Sesuai Nama Folder di Soal)
        # Folder untuk AI
        df_final.write.mode("append").parquet(f"{base_output}/ml_attendance")
        
        # Folder untuk Agregasi
        attendance_total.write.mode("overwrite").parquet(f"{base_output}/attendance_total")
        attendance_time.write.mode("overwrite").parquet(f"{base_output}/attendance_time")

        print(f"✅ Data Berhasil Disimpan di {base_output} pada {time.strftime('%H:%M:%S')}")
        
        # Interval simulasi (10 detik)
        time.sleep(10) 

except KeyboardInterrupt:
    print("\nIngestion dihentikan.")
    spark.stop()