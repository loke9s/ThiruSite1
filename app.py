#install flask 
from flask import Flask

#create the Flask app
app = Flask(__name__)

#define a route for the route '/'
@app.route ("/")

#define a function that returns a string 

def hello_world():
    return "Welcome to Lokesh Thirukural Website!"

if __name__ == "__main__":
    app.run(debug=True)
    #run the app in debug mode

    