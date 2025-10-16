from flask import Flask
from pymongo import MongoClient

# db connection class
class Db_conn:
    
    # DB connection function
    @staticmethod
    def db(table_name):
        try:
            mongoclient = MongoClient('mongodb://127.0.0.1:27017/')
            
            database = mongoclient['task_management']
            
            table = database[table_name]
            return table
        except:
            return {'error': 'db connection failed'}