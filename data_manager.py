#data_manager.py

import json
from movies_api import MovieApi
import os
FAV_FILE = "favorites.json"
class DataManager:

    def __init__(self):
        self.movies = []
        self.favourites = []
        self.load_favorites()

    def get_from_api(self,entry):
        api_movies = MovieApi(entry)
        self.movies = api_movies.get_data()

    def get_movies(self):
        return self.movies

    def add_to_favorite(self,movie):
        if movie not in self.favourites:
            self.favourites.append(movie)
            self.save_favorites()

    def save_favorites(self):
        with open(FAV_FILE,"w") as f:
            json.dump(self.favourites, f, indent=4)

    def get_favourites(self):
        return self.favourites

    def load_favorites(self):
        if os.path.exists(FAV_FILE):
            with open(FAV_FILE, "r") as f:
                self.favourites = json.load(f)


# data = DataManager()
# data.get_from_api("Batman")
# print(data.movies)