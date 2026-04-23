from pymongo import MongoClient, ASCENDING
import os
from dotenv import load_dotenv

load_dotenv()
_client = None
_db = None

def init_db(app):
    # פונקציה המבצעת את החיבור הראשוני למסד הנתונים
    global _client, _db
    mongo_uri = os.getenv("MONGO_URI")
    _client = MongoClient(mongo_uri)
    _db = _client["prod"] # בחירת בסיס הנתונים בשם prod
    
    # יצירת אינדקס על השדה is_completed לשיפור ביצועי שאילתות
    _db["tasks"].create_index([("is_completed", ASCENDING)])
    
    app.config["DB"] = _db # שמירת ה-DB בהגדרות האפליקציה של פלאסק
    
def get_collection(name):
    # פונקציית עזר לשליפת "טבלה" (Collection) ספציפית
    return _db[name]