# 🌦️ Weather Data API

A simple **Flask-based Weather API** that serves historical temperature data from weather stations. The API allows users to retrieve temperature data **by station**, **by date**, and **by year**, and also provides a basic web interface listing available stations.

---

## 🚀 Features

* List available weather stations
* Get temperature for a **specific station on a specific date**
* Get **all available temperature records** for a station
* Get **yearly temperature data** for a station
* RESTful API built with Flask
* Uses Pandas for fast data processing

---

## 🏗️ Project Structure

```
weather-api/
│
├── main.py                 # Flask application
├── data/
│   ├── stations.txt        # Weather station metadata
│   ├── TG_STAID000010.txt  # Sample temperature data per station
│   └── ...
├── templates/
│   └── home.html           # Homepage template
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/frankadane/Weather-API.git
cd weather-data-api
```

### 2️⃣ Create virtual environment (optional but recommended)

```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

### 3️⃣ Install dependencies

```bash
pip install flask pandas
```

### 4️⃣ Run the application

```bash
python main.py
```

The application will start at:

```
http://127.0.0.1:5001
```

---

## 🌐 API Endpoints

### 🔹 Home Page

```
GET /
```

Displays a list of available weather stations.

---

### 🔹 Temperature for a Station on a Specific Date

```
GET /api/v1/<station>/<date>
```

**Example:**

```
/api/v1/10/1988-10-22
```

**Response:**

```json
{
  "station": "10",
  "date": "1988-10-22",
  "temperature": 12.3
}
```

---

### 🔹 All Data for a Station

```
GET /api/v1/<station>
```

**Example:**

```
/api/v1/10
```

Returns all temperature records for the station.

---

### 🔹 Yearly Data for a Station

```
GET /api/v1/yearly/<station>/<year>
```

**Example:**

```
/api/v1/yearly/10/1988
```

Returns all records for the specified year.

---

## 🧠 How It Works

1. Flask handles incoming HTTP requests
2. Pandas loads and filters station and temperature data from text files
3. API endpoints return JSON responses
4. HTML template renders station metadata on the homepage

---

## 🖼️ Architecture Diagram

See the architecture diagram below for a high-level overview of how the system works.
![Project Architecture](doc/weather.png)

---

## 📌 Future Improvements

* Convert text files to a database (PostgreSQL / SQLite)
* Add caching for improved performance
* Deploy using Docker or cloud services (Azure / AWS / GCP)

---

🙏 Acknowledgment

This project was built while learning from tutorials by Ardit Sulce. His clear explanations and practical teaching style were instrumental in understanding Flask-based APIs and data-driven web applications.
Full credit and appreciation to Ardit Sulce for the educational content that inspired this implementation.

## 🧑‍💻 Author

**Frank Adane**
Data & BI Professional | AI & Analytics Enthusiast



---

⭐ If you like this project, give it a star on GitHub!
