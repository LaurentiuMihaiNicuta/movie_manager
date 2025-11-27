#movies_api.py
import requests

class MovieApi:
    API_KEY = 'GET YOUR OWN KEY OMDB API'
    TYPE = "movie"
    R = "json"
    URL = "http://www.omdbapi.com/"
    def __init__(self,movie_name):
        self.params = {
            "apikey": self.API_KEY,
            "s": movie_name,
            "type": self.TYPE,
            "r": self.R
        }


    def get_data(self):
        response = requests.get(self.URL,self.params)
        data = response.json()["Search"][0:4]
        return data


# batman = MovieApi("Batman")
# print(batman.get_data())
