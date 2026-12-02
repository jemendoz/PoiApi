from poiapi.persist import handler
import os

if not os.path.exists("data/database.db"):
    print("Started database creation...")
    os.mkdir("data")
    handler.create_database()
    handler.dummy_data_load()
