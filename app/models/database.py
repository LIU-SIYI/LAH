
import json
import os

class Database:
    def __init__(self, data_path=None):
        self._data = {}
        if data_path:
            self.load(data_path)

    def load(self, data_path):
        """Loads the JSON database from file."""
        if not os.path.exists(data_path):
            print(f"Error: Database file not found at {data_path}")
            return
            
        print(f"Loading database from {data_path}...")
        try:
            with open(data_path, 'r', encoding='utf-8') as f:
                self._data = json.load(f)
            print(f"Database loaded. Total records: {len(self._data)}")
        except Exception as e:
            print(f"Failed to load database: {e}")

    def get_by_id(self, item_id):
        """Retrieve a specific item by its 8-digit ID."""
        return self._data.get(str(item_id))

    def get_all_ids(self):
        """Returns a list of all IDs."""
        return list(self._data.keys())

    def iter_items(self):
        """Yields (id, item_data) pairs."""
        for item_id, item_data in self._data.items():
            yield item_id, item_data

# Global instance
db = Database()
