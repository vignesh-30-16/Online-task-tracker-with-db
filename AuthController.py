from config import Db_conn
import jwt
import datetime
from Validators import login_validator,signUp_validator

SECREATE_KEY = 'NAVEENKUMAR'

# user details class
class UserAuthentication:
    
    # login function
    @login_validator
    def login(self,data):
       
        user = self.users.find_one({'email':data['email'],'password':data['password']})
        
        if not user:
            return {'message':'User not found or Invalid credentials'},401
               
        return {'message':'Login success','token':self.jwt_hanling(user)},200
    
    # signUp function
    @signUp_validator
    def signup(self,data):
       
        create_user = self.users.insert_one({'name':data['name'],'email':data['email'],'password':data['password'],'created_at':datetime.datetime.now(),'updated_at':datetime.datetime.now()})
        inserted_one = list(self.users.find({'_id':create_user.inserted_id}))
        print(list(inserted_one))
        return {'message':'Signup success','token':self.jwt_hanling(inserted_one[0])}
    
    # Jwt function
    def jwt_hanling(self,data):
        token = jwt.encode({'id':str(data['_id']),'name':data['name'],'email':data['email'],'exp':datetime.datetime.utcnow()+datetime.timedelta(minutes=20)},SECREATE_KEY,algorithm='HS256')
        
        return token
    
    # used to send the table name
    @property
    def users(self):
        return Db_conn.db('users')    