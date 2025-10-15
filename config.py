from flask import Flask
from pymongo import MongoClient

class Db_conn:
    
    @staticmethod
    def db(table_name):
        try:
            mongoclient = MongoClient('mongodb://127.0.0.1:27017/')
            
            database = mongoclient['task_management']
            
            table = database[table_name]
            return table
        except:
            return {'error': 'db connection failed'}