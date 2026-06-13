from utils.fallback_loader import load_local_db


db = load_local_db()

print("Database Loaded Successfully")
print(db)