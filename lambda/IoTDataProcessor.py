import json
import os
import random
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

    device_id = "sensor1"
    temperature = round(random.uniform(25, 35), 2)
    humidity = round(random.uniform(50, 80), 2)

    cur.execute("""
        INSERT INTO sensor_data
        (device_id, temperature, humidity)
        VALUES (%s,%s,%s)
    """, (device_id, temperature, humidity))

    conn.commit()

    cur.close()
    conn.close()

    return {
        "statusCode": 200,
        "body": json.dumps({
            "device_id": device_id,
            "temperature": temperature,
            "humidity": humidity
        })
    }