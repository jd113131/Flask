from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello_world():
    return '<H1>Hello World!<H1>'


@app.route('/greet')
@app.route('/greet/<name>')
def greet(name=""):
    return f"Hello {name}"


@app.route('/f/<temperature>')
def convert_temperature_untis(temperature=0):
    try:
        fahrenheight = int(temperature)
        return (f"<H2>{fahrenheight}f is equal to:<H2></n>"
                f"<h1>{convert_celsius_to_fahrenheight(fahrenheight)} degrees celsius<h1>")
    except ValueError:
        return f"Invalid temperature provided: {temperature}"


def convert_celsius_to_fahrenheight(temperature):
    """Converts Celsius to Fahrenheit"""
    fahrenheit = temperature * 9.0 / 5 + 32
    return fahrenheit


if __name__ == '__main__':
    app.run()
