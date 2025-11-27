#movies_ui.py
import tkinter as tk
from tkinter import ttk
import sv_ttk
from data_manager import DataManager
import requests
from PIL import Image,ImageTk
from io import BytesIO

FONT = "Impact"

class MovieUi:

    def __init__(self):
        self.data = DataManager()
        self.window = tk.Tk()
        self.window.geometry("400x650")
        self.window.config(padx=20,pady=15)
        self.window.grid_columnconfigure(0, weight=1)
        self.window.grid_columnconfigure(1, weight=1)
        sv_ttk.use_dark_theme()

        self.title_label = ttk.Label(text="Your Movie Manager",font=(FONT,20,"italic"),padding=20)
        self.movie_entry = ttk.Entry()
        self.search_button = ttk.Button(text="Search Movie",command=self.search_movies)

        self.title_label.grid(row=0, column=0, columnspan=2)
        self.movie_entry.grid(row=1, column=0, sticky="ew", padx=(0, 10))
        self.search_button.grid(row=1, column=1, sticky="e")

        self.movies_frame = ttk.Frame(self.window)
        self.movies_frame.grid(row=2, column=0, columnspan=2, sticky="nsew")

        self.movie_frame = ttk.Frame(self.window)
        self.movie_frame.grid(row=3,column=0,columnspan=2,sticky="nsew")

        self.favourite_label = ttk.Label(text="Your Favourites")

        self.render_favorites()
        self.window.mainloop()

    def search_movies(self):
        entry = self.movie_entry.get()
        self.render_movies(entry)

    def render_movies(self,entry):
        self.data.get_from_api(entry)
        movies_data = self.data.get_movies()

        for widget in self.movies_frame.winfo_children():
            widget.destroy()

        for i,movie in enumerate(movies_data):
            name = movie["Title"]
            button = ttk.Button(self.movies_frame, text=name, width=30,
                                command=lambda m=movie:self.render_movie(m,self.data))
            button.grid(row=i, column=0, sticky="ew", pady=5)

    def render_movie(self,movie,data):
        print("showing the movie")

        for widget in self.movie_frame.winfo_children():
            widget.destroy()

        title = ttk.Label(self.movie_frame, text=movie["Title"], font=(FONT, 14, "italic"))
        title.grid(row=0, column=0, pady=(10, 10), sticky="n")

        poster_url = movie["Poster"]

        if poster_url and poster_url != "N/A":
            try:
                response = requests.get(poster_url)
                img_data = response.content

                img = Image.open(BytesIO(img_data))
                img = img.resize((100,150))
                poster = ImageTk.PhotoImage(img)

                poster_label = ttk.Label(self.movie_frame, image=poster)
                poster_label.image = poster
                poster_label.grid(row=1, column=0, pady=10)
            except Exception as e:
                print("ERROR PROCESSING THE IMAGE", e)

        favorite_button = ttk.Button(self.movie_frame,text="Add to favorite",command=lambda m=movie:data.add_to_favorite(movie))
        favorite_button.grid(row=2, column=0, pady=(10, 10), sticky="n")

    def render_favorites(self):
        for widget in self.movies_frame.winfo_children():
            widget.destroy()

        favorites = self.data.get_favourites()

        ttk.Label(self.movies_frame, text="Your Favorites:",
                  font=(FONT, 14)).grid(row=0, column=0, pady=5)

        for i, fav in enumerate(favorites, start=1):
            ttk.Label(self.movies_frame, text=f"{fav["Title"]} {fav["Year"]}").grid(
                row=i, column=0, sticky="w", pady=2
            )

