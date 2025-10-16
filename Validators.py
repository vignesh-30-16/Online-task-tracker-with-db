from flask import request,jsonify
from functools import wraps
import jwt

# login validation 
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

# signup validation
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

# jwt validation and decode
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

# tasks inputs validation
def tasks_inputs_validations(func):
    
    def wrapper(*args,**kwrgs):
        
        fields = ['title','description','status','priority','due_date']
        
        for field in fields:
            if field not in args[1]:
                return {'message':f'{field} is required'}
        
     
        result = func(*args,**kwrgs)
        return result
        
    return wrapper
   
# update inputs validation
def update_task_validation(func):
    
    def wrapper(*args,**kwrgs):
        
        fields = ['status','priority','due_date']
        
        if not kwrgs['data']:
            return {'message':'Update this task you need to send some data'}
        for field in fields:
            if  field not in kwrgs['data']:
                return {'message':f'{field} is required field'}  
    
        result = func(*args,**kwrgs)
        return result
        
    return wrapper


                