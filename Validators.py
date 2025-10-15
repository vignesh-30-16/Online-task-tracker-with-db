from flask import request
from functools import wraps
import jwt


def login_validator(func):
    
    def wrapper(*args,**kwrgs):
        
        if request.headers.get('Authorization'):
            return {'message':'User already logged in'}
        data = args[1]
        if data.get('email',False) and data.get('password',False):
            result = func(*args,**kwrgs)
            return result
        else:
            return {'message':'email or password cannot be empty'}
        
    return wrapper

def signUp_validator(func):
    
    @wraps(func)
    def wrapper(*args,**kwrgs):
       
        if request.headers.get('Authorization'):
            return {'message':'User already logged in'}
        data = args[1]
        if data.get('name',False) and data.get('email',False) and data.get('password',False):
            result = func(*args,**kwrgs)
            return result
    return wrapper

def jwt_validator(func):
    
    @wraps(func)
    def wrapper(*args,**kwrgs):
        token = None
        
        if 'Authorization' in request.headers :
            auth_header = request.headers['Authorization']
            if auth_header.startswith('Bearer'):
                token = request.headers['Authorization'].split(' ')[1]
        
        if not token:
            return {'message':"Auth failed login required"}
        try:
            user = jwt.decode(token,'NAVEENKUMAR',algorithms='HS256')
            request.user = user
        except jwt.ExpiredSignatureError:
            return {'message':'token expired login now'}
        except jwt.InvalidTokenError:
            return {'message':'Invalid token login now'}   
        
        return func(*args,**kwrgs)   
    return wrapper
   
                