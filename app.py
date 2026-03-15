from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "899db5a2f81469d6c6810816f5ca5e7b"

@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    city = None
    error = None

    if request.method == "POST":
        city = request.form.get("city")
        if city:
            url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
            r = requests.get(url)
            print("STATUS CODE:", r.status_code, r.text)
            if r.status_code == 200:
                weather = r.json()
            else:
                error = f"City not found or API error: {r.status_code}"
        else:
            error = "Please enter a city name"

    return render_template("index.html", weather=weather, city=city, error=error)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

