from pymongo import MongoClient

def save_to_mongo(df, mongo_uri, db_name, collection_name):
    client = MongoClient(mongo_uri)
    db = client[db_name]
    collection = db[collection_name]

    # Clear previous records to avoid duplicates (optional)
    collection.delete_many({})

    # Insert new records
    collection.insert_many(df.to_dict('records'))
