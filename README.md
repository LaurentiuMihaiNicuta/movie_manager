# 🎬 Movie Manager App

A Python application that allows users to search for movies via the OMDb API and save favorites locally.  
It features a clean dark-themed Tkinter UI and poster display for selected movies.

---

## 🚀 Features
- Real-time movie search using OMDb API
- Movie title + poster display in UI
- Save favorite movies to a local JSON file
- Favorites persist between sessions
- Organized OOP architecture
- Dark mode UI using `sv_ttk`

---

## 🧩 Project Structure

| File | Description |
|------|-------------|
| `main.py` | Application entry point |
| `movies_ui.py` | Tkinter UI rendering and user interactions |
| `data_manager.py` | Manages API calls and favorites storage |
| `movies_api.py` | Handles HTTP requests to the OMDb API |
| `favorites.json` | Auto-generated storage for saved movies |

---

## 🔍 How It Works
1. Launch the app → the graphical UI appears
2. User searches for a movie (e.g. Batman)
3. App fetches data from OMDb API
4. User selects a movie to:
   - View title + poster
   - Add to favorites
5. Favorites list updates instantly and is saved locally

---

## 🛠 Technologies Used
- Python 3
- Tkinter
- `sv_ttk` (Dark theme styling)
- Requests (API communication)
- Pillow (image processing)
- OMDb API

---

## 📦 Installation & Usage

```sh
# Clone this repository
git clone https://github.com/your-username/movie-manager.git

cd movie-manager

# Install required dependencies
pip install requests pillow sv_ttk

# Run the program
python main.py


