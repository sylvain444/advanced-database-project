
import os
from urllib.parse import quote_plus
from pymongo import MongoClient

def get_database():
    username = quote_plus(os.environ["MONGODB_USERNAME"])
    password = quote_plus(os.environ["MONGODB_PASSWORD"])

    uri = (
        f"mongodb+srv://{username}:{password}"
        "@ohiocrimecluster.oyehpm8.mongodb.net/"
        "?retryWrites=true&w=majority&appName=OhioCrimeCluster"
    )

    client = MongoClient(uri, serverSelectionTimeoutMS=10000)
    client.admin.command("ping")

    return client["ohio_crime"]
