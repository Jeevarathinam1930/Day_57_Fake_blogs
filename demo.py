from flask import Flask,render_template
from datetime import date
import requests
app = Flask(__name__)

@app.route('/')
def hellow_world():
    return "<h1>Hi Enter your name to find the age and gender</h1>"
@app.route('/<name>')
def guess(name):
    current_year = date.today().year
    response_gender = requests.get(url=f"https://api.genderize.io?name={name}")
    result_gender=response_gender.json()
    gender=result_gender["gender"]
    response_age = requests.get(url=f"https://api.agify.io?name={name}")
    result_age=response_age.json()
    age=result_age["age"]
    return render_template("index.html",year=current_year,gender=gender,age=age,name=name)
@app.route('/blogs/<num>')
def blog(num):
    response=requests.get("https://api.npoint.io/c790b4d5cab58020d391")
    response_blogs=response.json()
    return render_template("blogs.html",all_blogs=response_blogs)
if __name__ == "__main__":
    app.run(debug=True)






