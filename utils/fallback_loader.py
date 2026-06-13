import json
from pathlib import Path


class DatabaseLoader:

    @staticmethod
    def load():
        db_path = Path("data/passport_db.json")

        try:
            with open(db_path, "r", encoding="utf-8") as file:
                return json.load(file)

        except FileNotFoundError:
            print("Local database not found.")
            return {}

        except json.JSONDecodeError:
            print("Database format invalid.")
            return {}

        except Exception as e:
            print(f"Unexpected error: {e}")
            return {}