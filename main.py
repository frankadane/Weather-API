from flask import Flask, render_template, jsonify
import pandas as pd
import os

app = Flask(__name__)

stations = pd.read_csv('data/stations.txt', skiprows=17)
stations = stations[["STAID", "STANAME                                 "]]

@app.route("/")
def home():
    return render_template("home.html", data=stations.to_html())

def load_station_file(station):
    filename = f"data/TG_STAID{str(station).zfill(6)}.txt"
    if not os.path.exists(filename):
        return None
    return filename

@app.route("/api/v1/<station>/<date>")
def temperature_by_date(station, date):
    filename = load_station_file(station)
    if not filename:
        return jsonify({"error": "Station not found"}), 404

    df = pd.read_csv(filename, skiprows=20, parse_dates=["    DATE"])
    record = df.loc[df["    DATE"] == date]

    if record.empty:
        return jsonify({"error": "No data for the given date"}), 404

    temperature = record["   TG"].squeeze() / 10

    return {
        "station": station,
        "date": date,
        "temperature": temperature
    }

@app.route("/api/v1/<station>")
def all_dates(station):
    filename = load_station_file(station)
    if not filename:
        return jsonify({"error": "Station not found"}), 404

    df = pd.read_csv(filename, skiprows=20, parse_dates=["    DATE"])
    return df.to_dict(orient="records")

@app.route("/api/v1/yearly/<station>/<year>")
def yearly(station, year):
    filename = load_station_file(station)
    if not filename:
        return jsonify({"error": "Station not found"}), 404

    df = pd.read_csv(filename, skiprows=20)
    df["    DATE"] = df["    DATE"].astype(str)

    yearly_data = df[df["    DATE"].str.startswith(str(year))]

    if yearly_data.empty:
        return jsonify({"error": "No data for the given year"}), 404

    return yearly_data.to_dict(orient="records")

if __name__ == "__main__":
    app.run(debug=True, port=5001)
