from flask import Flask,jsonify,request
from AuthController import UserAuthentication
from Validators import jwt_validator
from taskController import TasksDetails
from UserController import UserController


app = Flask(__name__)

app.secret_key = 'qwertyuiop'

#################################
## Login and signup route

@app.route('/login',methods = ['POST'])
@app.route('/register',methods = ['POST'])
def home():
    
    data = request.get_json()
    if 'login' in request.url:
        return jsonify(UserAuthentication().login(data))
    else:
        return jsonify(UserAuthentication().signup(data)) 

############################################
## task routs    
    
@app.route('/createtask',methods=['POST'])
@jwt_validator
def taskpost():
    
    data = request.json
    
    
    return jsonify(TasksDetails().create_task(data))

@app.route('/gettask/<id>')
@app.route('/gettask')
@jwt_validator
def taskget(id=None):
    
    return (jsonify(TasksDetails().show_tasks(id)))

@app.route('/updatetasks/<task_id>',methods=['PUT'])
@jwt_validator
def taskupdate(task_id):
    
    data = request.json
    
    return jsonify(TasksDetails().update_tasks(task_id,data=data))

@app.route('/deletetask/<task_id>',methods=['DELETE'])
@jwt_validator
def taskdelete(task_id):
    
    return jsonify(TasksDetails().delete_tasks(task_id))


@app.route('/filtertask/<field>',methods=['GET'])
@jwt_validator
def filterforpriority(field):
    
        return jsonify(TasksDetails().filter(field))
    
@app.route('/taskSort/<type>')   
@jwt_validator
def sorting(type):
    
    return jsonify(TasksDetails().task_sort(type)) 

# ########################################
# User update route

@app.route("/updateuser",methods = ['POST'])
@jwt_validator
def userupdate():
    return jsonify(UserController().update_user())


if __name__ == '__main__':
    app.run(debug=True)