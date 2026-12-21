from flask import Flask

app=Flask(__name__)
@app.route('/welcome')
def welcome():
    return "<center><big>welcome to flaskapp </big></center>"


if __name__=='__main__':
    app.run(debug=True)
