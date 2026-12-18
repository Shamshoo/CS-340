from pymongo import MongoClient


class AnimalShelter(object):
    """CRUD operations for the animals collection in MongoDB"""

    def __init__(self, username, password):
        # Connection settings for the Codio MongoDB instance
        HOST = 'localhost'
        PORT = 27017
        DB = 'aac'
        COL = 'animals'

        # Connect using the aacuser account (created in the admin database)
        self.client = MongoClient('mongodb://%s:%s@%s:%d/?authSource=admin' % (username, password, HOST, PORT))
        self.database = self.client['%s' % (DB)]
        self.collection = self.database['%s' % (COL)]

    def create(self, data):
        """Insert a document. Returns True if it worked, otherwise False."""
        if data is None or not isinstance(data, dict) or len(data) == 0:
            print("Create failed: data must be a non-empty dictionary")
            return False

        try:
            result = self.collection.insert_one(data)
            return result.acknowledged
        except Exception as e:
            print("Create failed:", e)
            return False

    def read(self, query):
        """Find documents that match the query. Returns a list, or an empty list on failure."""
        if query is None or not isinstance(query, dict):
            print("Read failed: query must be a dictionary")
            return []

        try:
            # find() returns a cursor, so turn it into a list
            cursor = self.collection.find(query)
            return list(cursor)
        except Exception as e:
            print("Read failed:", e)
            return []

    def update(self, query, new_values):
        """Update all documents that match the query. Returns the number modified."""
        if query is None or not isinstance(query, dict):
            print("Update failed: query must be a dictionary")
            return 0
        if new_values is None or not isinstance(new_values, dict) or len(new_values) == 0:
            print("Update failed: new values must be a non-empty dictionary")
            return 0

        # Wrap plain key/value pairs in $set so only those fields change
        if not any(key.startswith('$') for key in new_values):
            new_values = {'$set': new_values}

        try:
            result = self.collection.update_many(query, new_values)
            return result.modified_count
        except Exception as e:
            print("Update failed:", e)
            return 0

    def delete(self, query):
        """Delete all documents that match the query. Returns the number removed."""
        # An empty query would delete the whole collection, so block it
        if query is None or not isinstance(query, dict) or len(query) == 0:
            print("Delete failed: query must be a non-empty dictionary")
            return 0

        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except Exception as e:
            print("Delete failed:", e)
            return 0
