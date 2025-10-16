from flask import request
from bson import ObjectId
from bson.errors import InvalidId
from config import Db_conn

# user function class
class UserController:
   
#    update user function
    def update_user(self):
        data = request.json
        user_id = request.user['id']

        try:
            obj_id = ObjectId(user_id)
        except InvalidId:
            return {"Error": "Invalid User ID"}, 400

        update_data = {}
        for field in ["name", "email", "password"]:
            if field in data:
                update_data[field] = data[field]

        if update_data:
            result = self.users.update_one({"_id": obj_id}, {"$set": update_data})
            
            if result.modified_count == 0:
                return {"Message": "No changes made"}, 200

            return {"Message": "User Updated"}, 200
        else:
            return {"Error": "No data to update"}, 400

    # used to send the table name
    @property
    def users(self):
        return Db_conn.db('users')