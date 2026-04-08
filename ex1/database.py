from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["jeu_rpg"]

collection_persos   = db["personnages"]
collection_monstres = db["monstres"]
collection_equipes  = db["equipes"]

