# aws-iot-sensor-dashboard
# ☁️ IoT Sensor Dashboard using AWS

A cloud-native IoT Sensor Dashboard built completely on AWS that automatically generates, stores, serves, and visualizes sensor data in real time.

The project demonstrates a complete serverless IoT data pipeline using AWS Lambda, API Gateway, Amazon RDS PostgreSQL, Amazon S3 Static Website Hosting, and Amazon EventBridge Scheduler.

---

## 📸 Dashboard

<img width="2846" height="1524" alt="image" src="https://github.com/user-attachments/assets/94755968-9b8d-4a21-90a9-9d915cd9068b" />


---

## 🏗️ Architecture

(Add your AWS architecture diagram here)

```
                EventBridge Scheduler
                        │
                        ▼
              IoTDataProcessor Lambda
                        │
                        ▼
               Amazon RDS PostgreSQL
                        │
                        ▼
             SensorDataAPI Lambda
                        │
                        ▼
                  API Gateway
                        │
                        ▼
            Amazon S3 Static Website
                        │
                        ▼
                  User Dashboard
```

---

# 🚀 Features

- Real-time IoT Dashboard
- Automatic sensor data generation every 5 minutes
- Stores readings in PostgreSQL
- REST API using API Gateway
- Serverless backend using AWS Lambda
- Static website hosted on Amazon S3
- Responsive dashboard UI
- Auto-refresh every 5 seconds
- Latest sensor values displayed in dashboard cards
- Historical sensor readings displayed in a table

---

# 🛠 AWS Services Used

| Service | Purpose |
|----------|----------|
| AWS Lambda | Generate sensor data & API backend |
| Amazon RDS (PostgreSQL) | Store sensor readings |
| Amazon API Gateway | Expose REST API |
| Amazon S3 | Host frontend dashboard |
| Amazon EventBridge Scheduler | Trigger Lambda every 5 minutes |
| IAM | Secure permissions |
| CloudWatch | Logging and monitoring |

---

# 📂 Project Structure

```
IoT-Sensor-Dashboard
│
├── frontend
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── lambda
│   ├── IoTDataProcessor.py
│   ├── SensorDataAPI.py
│   └── SensorDataAnalysis.py
│
├── screenshots
│   ├── dashboard.png
│   ├── architecture.png
│   └── aws-console.png
│
├── README.md
└── .gitignore
```

---

# ⚙️ Project Workflow

### 1. EventBridge Scheduler

Runs automatically every **5 minutes**.

↓

### 2. IoTDataProcessor Lambda

Generates random IoT sensor readings including:

- Device ID
- Temperature
- Humidity
- Timestamp

↓

### 3. Amazon RDS PostgreSQL

Stores all generated sensor readings in the `sensor_data` table.

↓

### 4. SensorDataAPI Lambda

Retrieves the latest sensor data from PostgreSQL.

↓

### 5. API Gateway

Exposes the Lambda through a REST endpoint.

↓

### 6. Amazon S3 Website

Hosts the dashboard that fetches live data from the API every 5 seconds.

---

# 🗄 Database Schema

## sensor_data

| Column | Type |
|----------|----------|
| device_id | VARCHAR |
| temperature | FLOAT |
| humidity | FLOAT |
| timestamp | TIMESTAMP |

---

# 💻 Technologies Used

### Frontend

- HTML5
- CSS3
- JavaScript (Vanilla)

### Backend

- Python
- psycopg2

### Database

- PostgreSQL

### Cloud

- AWS Lambda
- Amazon RDS
- Amazon API Gateway
- Amazon EventBridge
- Amazon S3
- IAM
- CloudWatch

---

# 🔄 Data Flow

```
EventBridge
      │
      ▼
IoTDataProcessor Lambda
      │
      ▼
Amazon RDS PostgreSQL
      │
      ▼
SensorDataAPI Lambda
      │
      ▼
API Gateway
      │
      ▼
S3 Hosted Dashboard
      │
      ▼
Browser
```

---

# 📊 Dashboard Features

- Live temperature card
- Live humidity card
- Latest sensor readings table
- Auto-refresh every 5 seconds
- Responsive design
- Modern cloud dashboard UI

---

# 📌 Challenges Solved During Development

- Configured Amazon RDS PostgreSQL connectivity
- Connected Lambda with PostgreSQL using psycopg2
- Hosted frontend using Amazon S3 Static Website Hosting
- Configured API Gateway REST endpoints
- Resolved CORS issues
- Fixed S3 website configuration (index.html and error.html)
- Configured IAM execution roles
- Debugged EventBridge Scheduler permissions
- Connected EventBridge Scheduler to Lambda
- Enabled automatic sensor generation every 5 minutes
- Implemented automatic dashboard refresh

---

# ▶️ How to Run

1. Clone the repository

```bash
git clone https://github.com/yourusername/IoT-Sensor-Dashboard.git
```

2. Deploy the Lambda functions.

3. Create an Amazon RDS PostgreSQL database.

4. Update the Lambda environment variables.

5. Configure API Gateway.

6. Upload frontend files to an S3 bucket.

7. Enable Static Website Hosting.

8. Create an EventBridge Scheduler to invoke the `IoTDataProcessor` Lambda every 5 minutes.

9. Open the S3 website URL.

---

# 🌟 Future Improvements

- User authentication
- Historical graphs using Chart.js
- MQTT integration with real IoT devices
- Amazon SNS alerts
- CloudWatch monitoring dashboard
- Device management
- Sensor health monitoring
- Data analytics dashboard

---

# 📷 Screenshots

### Dashboard

<img width="2846" height="1524" alt="image" src="https://github.com/user-attachments/assets/3883124f-ffdb-411c-8662-e131344526ce" />


### AWS Architecture

<img width="800" height="450" alt="image" src="https://github.com/user-attachments/assets/c65ff600-f593-44e4-889b-c7a66cb29add" />


### Lambda Functions

<img width="2864" height="1206" alt="image" src="https://github.com/user-attachments/assets/acbb3a84-2f2b-48b0-84ef-4c745420243b" />


### EventBridge Scheduler

<img width="2324" height="786" alt="image" src="https://github.com/user-attachments/assets/e8d29ba3-59e0-4215-ab80-5783fbcaf85b" />


### API Gateway

<img width="2264" height="528" alt="image" src="https://github.com/user-attachments/assets/3c2fd91c-fcee-45a1-b01f-f408aef01c60" />


---

# 👨‍💻 Author

**Rudraraju Surya Moksha**

B.Tech Computer Science

Cloud Computing | AWS | Full Stack Development

GitHub: https://github.com/moksha3110


---

# ⭐ If you found this project useful, consider giving it a star!
