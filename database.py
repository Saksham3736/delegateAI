from pymongo import MongoClient
from pymongo.server_api import ServerApi
from config import MONGODB_URI
from config import DB_NAME
import json

# databse references to perform direct CRUD operations
mongo_client = MongoClient(MONGODB_URI, server_api=ServerApi('1'))
db = mongo_client[DB_NAME]
tasks_collection = db['tasks']
contacts_collection = db['contacts']

class DBHelper:
    
    def __init__(self, db_name=DB_NAME):
        
        self.client = MongoClient(MONGODB_URI, server_api=ServerApi('1'))
        
        # here database variable saves the databse in which collection needs to be stored
        self.db = self.client[db_name]
        print("[DBHelper] Connection created")
        
        
    def select_collection(self, collection_name='users'):
        # here, collection variable -> self.db refers to the selected db and collection_name refers to the collection (table)
        self.collection = self.db[collection_name]
        print("[DBHelper] Collection Selected:", collection_name)
        
    
    def save_data(self, data):
        # here inserted_data_id stores the id of data stored in mongodb
        # insert_one function is used to insert the data
        inserted_data_id = self.collection.insert_one(data)
        print("[DBHelper] Document Saved. Id is:", inserted_data_id)
        
    def save_many(self, data):
        # here inserted_data_id stores the id of data stored in mongodb
        # insert_one function is used to insert the data
        inserted_data_id = self.collection.insert_many(data)
        print("[DBHelper] Document Saved. Id is:", inserted_data_id)
    
    # whenever we are retrieving the dataset(documents) from mongodb using retrieve(), and apply loop to print each data(document) from dataset
    # the type of document is dict -> we are getting dictionary type of data
    
    def retrieve(self, condition=None):
        # result = self.collection.find()
        result = self.collection.find(condition) 
        print("[DBHelper] Documents retrieved. result is:", result)
        
        # for document in result: # documents in result 
        #     print(document)
              
        return result  
    
    def update(self, condition=None, document_to_update=None):
        result = self.collection.update_one(
            condition,
            {
                '$set': document_to_update
            }
        )
        print("[DBHelper] Document updated, ", result)
        
    def delete(self, condition=None):
        result = self.collection.delete_one(condition)
        print("[DBHelper] Document Deleted", result)
        
        
        
        
        
def save_contacts():
    # opening the file in read mode
    file = open('contacts.json', 'r')
    
    # reading the file
    contacts = file.read()
    
    # converting the json(string) into dictionary using .loads()
    contacts_dictionary = json.loads(contacts)
    
    print(contacts_dictionary, type(contacts_dictionary))
    
    # Capture the list of contacts from JSON
    contacts_to_save = contacts_dictionary['contacts']

    # Creating db object for DBHelper and saving the contacts
    db = DBHelper()
    db.select_collection('contacts')
    db.save_many(contacts_to_save)
    print("Contacts saved Successfully!")