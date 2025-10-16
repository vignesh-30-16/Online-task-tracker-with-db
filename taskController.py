from bson import ObjectId
from flask import request
import datetime
from config import Db_conn
from Validators import tasks_inputs_validations, update_task_validation

# task functions class
class TasksDetails:

    # used to send the table name
    @property
    def tasks(self):
        return Db_conn.db("taskDetails")

    # create tasks
    @tasks_inputs_validations
    def create_task(self, data):
        logged_in_user_id = request.user["id"]

        priority = {"high": 1, "medium": 2, "low": 3}

        task_data = {
            "title": data.get("title"),
            "description": data.get("description"),
            "status": True if data["status"] == "completed" else False,
            "priority": priority[data["priority"]],
            "due_date": data.get("due_date"),
            "user_id": logged_in_user_id,
            "created_at": datetime.datetime.now(),
            "updated_at": datetime.datetime.now(),
        }

        result = self.tasks.insert_one(task_data)
        task_data["_id"] = str(result.inserted_id)
        return task_data, 201

    # show the tasks one and all
    def show_tasks(self, id):

        logged_in_user = request.user["id"]
        if id:
            tasks = list(self.tasks.find({"_id": ObjectId(id)}))
        else:
            tasks = list(self.tasks.find({"user_id": logged_in_user}))

        priority_map = {1: "high", 2: "medium"}
        for task in tasks:
            task["_id"] = str(task["_id"])
            task["priority"] = priority_map.get(task["priority"], "low")
            task["status"] = "completed" if task["status"] else "pending"

        if not tasks:
            return {"message": "there is no tasks here"}

        return tasks

# update tasks
    @update_task_validation
    def update_tasks(self, task_id, data):

        priority = {"high": 1, "medium": 2}

        task_data = {
            "status": True if data["status"] == "completed" else False,
            "priority": priority.get(data["priority"], "low"),
            "due_date": data.get("due_date"),
            "updated_at": datetime.datetime.now(),
        }

        update_function = self.tasks.update_one(
            {"_id": ObjectId(task_id)}, {"$set": task_data}
        )

        if update_function.matched_count == 0:
            return {"error": "Task not found or not yours"}, 404

        updated = self.tasks.find_one({"_id": ObjectId(task_id)})
        updated["_id"] = str(updated["_id"])
        return {"message": "Task updated successfully", "updated task": updated}, 200

# delete tasks
    def delete_tasks(self, task_id):

        delete_function = self.tasks.delete_one({"_id": ObjectId(task_id)})

        if delete_function.deleted_count == 0:
            return {"error": "Task not found or not yours"}, 404

        return {"message": "Task deleted successfully"}, 200

# filter functions
    def filter(self, field):

        user_id = request.user["id"]
# filter for priority
        if field.isdigit():

            priority = int(field)

            if priority not in (1, 2, 3):
                return {
                    "error": "Invalid priority value. Use 'high', 'medium', or 'low'."
                }, 400

            result = list(self.tasks.find({"user_id": user_id, "priority": priority}))

            if not result:
                return {"message": "No tasks found for this priority."}, 200

            priority_map = {1: "high", 2: "medium"}
            for task in result:
                task["_id"] = str(task["_id"])
                task["priority"] = priority_map.get(task["priority"], "low")
                task["status"] = "completed" if task["status"] else "pending"
                
# filter for status
        else:

            if field not in ["true", "false"]:
                return {
                    "error": "Invalid priority value. Use 'true',  or 'false'."
                }, 400

            statuus = None

            if field == "true":
                statuus = True
            else:
                statuus = False

            result = list(self.tasks.find({"user_id": user_id, "status": statuus}))
            if not result:
                return {"message": "NO data found in this status"}, 200

            priority_map = {1: "high", 2: "medium"}
            for task in result:
                task["_id"] = str(task["_id"])
                task["priority"] = priority_map.get(task["priority"], "low")
                task["status"] = "completed" if task["status"] else "pending"

        return result

# sort functions
    def task_sort(self, data):

        tasks = list(self.tasks.find({"user_id": request.user["id"]}))
        priority_map = {1: "high", 2: "medium"}
        for task in tasks:
            task["_id"] = str(task["_id"])
            task["priority"] = priority_map.get(task["priority"], "low")
            task["status"] = "completed" if task["status"] else "pending"
        if int(data) > 0:
            tasks.sort(key=lambda x: x["due_date"])
        else:
            tasks.sort(key=lambda x: x["due_date"], reverse=True)

        return tasks
