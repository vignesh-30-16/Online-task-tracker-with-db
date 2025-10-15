from flask import Flask,jsonify,request
from AuthController import UserAuthentication
from Validators import jwt_validator


app = Flask(__name__)

app.secret_key = 'qwertyuiop'

@app.route('/login',methods = ['POST'])
@app.route('/register',methods = ['POST'])
def home():
    
    data = request.get_json()
    if 'login' in request.url:
        return jsonify(UserAuthentication().login(data))
    else:
        return jsonify(UserAuthentication().signup(data)) 
    
    
if __name__ == '__main__':
    app.run(debug=True)