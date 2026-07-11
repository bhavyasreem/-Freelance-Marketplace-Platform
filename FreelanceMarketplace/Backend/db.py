import pymongo
from pymongo import MongoClient
import urllib.parse

# Connection URI
MONGO_URI = "mongodb+srv://ganeshmekala608_db_user:Ganesh%40143@cluster0.vfipasx.mongodb.net/"

try:
    client = MongoClient(MONGO_URI)
    db = client["freelance_marketplace"]
    # Verify connection
    client.admin.command('ping')
    print("Successfully connected to MongoDB Atlas!")
except Exception as e:
    print(f"Error connecting to MongoDB: {e}")
    client = None
    db = None

# Collections
freelancers_col = db["freelancers"] if db is not None else None
clients_col = db["clients"] if db is not None else None
projects_col = db["projects"] if db is not None else None
bids_col = db["bids"] if db is not None else None
contracts_col = db["contracts"] if db is not None else None
counters_col = db["counters"] if db is not None else None

def get_next_sequence(name, start_val=101):
    if counters_col is None:
        return start_val
    counter = counters_col.find_one({"_id": name})
    if not counter:
        counters_col.insert_one({"_id": name, "seq": start_val})
        return start_val
    ret = counters_col.find_one_and_update(
        {"_id": name},
        {"$inc": {"seq": 1}},
        return_document=pymongo.ReturnDocument.AFTER
    )
    return ret["seq"]

def serialize_doc(doc):
    if doc is None:
        return None
    d = dict(doc)
    if "_id" in d:
        d["_id"] = str(d["_id"])
    return d

def serialize_list(cursor):
    return [serialize_doc(doc) for doc in cursor]
