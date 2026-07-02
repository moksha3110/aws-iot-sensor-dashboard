import json
import os
import psycopg2

def lambda_handler(event, context):

    conn = psycopg2.connect(
        host=os.environ["DB_HOST"],
        database=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        port=os.environ["DB_PORT"]
    )

    cur = conn.cursor()

    cur.execute("""
        SELECT
            AVG(temperature),
            AVG(humidity),
            MAX(temperature),
            MIN(temperature)
        FROM sensor_data;
    """)

    result = cur.fetchone()

    avg_temp = float(result[0])
    avg_humidity = float(result[1])
    max_temp = float(result[2])
    min_temp = float(result[3])

    cur.execute("""
        INSERT INTO sensor_analysis
        (avg_temperature, avg_humidity, max_temperature, min_temperature)
        VALUES (%s,%s,%s,%s)
    """, (avg_temp, avg_humidity, max_temp, min_temp))

    conn.commit()

    cur.close()
    conn.close()

    return {
        "statusCode": 200,
        "body": json.dumps({
            "Average Temperature": avg_temp,
            "Average Humidity": avg_humidity,
            "Maximum Temperature": max_temp,
            "Minimum Temperature": min_temp
        })
    }