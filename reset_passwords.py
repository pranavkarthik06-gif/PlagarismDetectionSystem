"""Reset all user passwords to password123 and ensure correct statuses."""
import bcrypt
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=5000)
db = client["plagguard"]

pw_hash = bcrypt.hashpw(b"password123", bcrypt.gensalt()).decode("utf-8")

# Update all users
for user in db.users.find():
    db.users.update_one(
        {"_id": user["_id"]},
        {"$set": {"password_hash": pw_hash, "status": "active"}}
    )
    print(f"  Reset: {user['email']} (role: {user['role']}, status: active)")

print("\nAll passwords reset to: password123")
client.close()
