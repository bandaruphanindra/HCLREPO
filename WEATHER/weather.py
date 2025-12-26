from flask import Flask, render_template, request
import json
import urllib.request

app = Flask(__name__)

# Store your API key as an environment variable or in a secure manner
API_KEY = '9a1e3c5cf3894a2ceeba7742fa71244b'

@app.route('/', methods=['POST', 'GET'])
def weather():
    if request.method == 'POST':
        city = request.form['city']
    else:
        city = 'vijayawada'

    url = f'http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}'
    try:
        response = urllib.request.urlopen(url)
        data = json.load(response)

        temperature_kelvin = data['main']['temp']
        temperature_celsius = temperature_kelvin - 273.15

        weather_data = {
            "city": data['name'],
            "country_code": data['sys']['country'],
            "coordinate": f"{data['coord']['lon']} {data['coord']['lat']}",
            "temp": f"{temperature_kelvin:.2f}°K",
            "temp_cell": f"{temperature_celsius:.2f}°C",
            "pressure": data['main']['pressure'],
            "humidity": data['main']['humidity'],
        }

        return render_template('index1.html', data=weather_data)

    except Exception as e:
        error_message = f"An error occurred: {str(e)}"
        return render_template('error.html', error=error_message)

if __name__ == '__main__':
    app.run(debug=True)