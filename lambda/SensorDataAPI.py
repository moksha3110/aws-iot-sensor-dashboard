import json
import psycopg2
import os

DB_HOST = "iot-postgres-db.c216y866cpl2.us-east-1.rds.amazonaws.com"
DB_NAME = "postgres"
DB_USER = "postgres"
DB_PASSWORD = "YOUR_RDS_PASSWORD"

def lambda_handler(event, context):
    conn = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password="Hyderabad123"
    )

    cur = conn.cursor()

    cur.execute("""
        SELECT device_id, temperature, humidity, timestamp
        FROM sensor_data
        ORDER BY timestamp DESC
        LIMIT 20;
    """)

    rows = cur.fetchall()

    data = []
    for row in rows:
        data.append({
            "device_id": row[0],
            "temperature": float(row[1]),
            "humidity": float(row[2]),
            "timestamp": str(row[3])
        })

    cur.close()
    conn.close()

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*"
        },
        "body": json.dumps(data)
    }