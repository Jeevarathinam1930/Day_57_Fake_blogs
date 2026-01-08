from flask import Flask, render_template
from post import Post
import requests
num=0
response = requests.get("https://api.npoint.io/c790b4d5cab58020d391").json()
all_blogs=[]
for blog in response:
    blog_items=Post(blog["id"],blog["title"],blog["subtitle"],blog["body"])
    all_blogs.append(blog_items)
app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html",all_blogs=all_blogs)

@app.route('/post/<int:num>')
def post(num):
    for blog in all_blogs:
        if blog.id==num:
            found=blog
    return render_template("post.html",blog=found)

if __name__ == "__main__":
    app.run(debug=True)
