# Movie Recommendation System

A beginner-friendly Flask web app that recommends movies using a hybrid approach:
- **Content-based filtering:** TF-IDF features from movie genres and plot summaries, compared with cosine similarity.
- **Collaborative filtering:** item-based similarity calculated from the included user-rating matrix.
- **Hybrid ranking:** combines content similarity (65%) and collaborative similarity (35%).

The included CSV files are a small sample dataset so the project runs immediately. They are intended for demonstration, not production accuracy.

## Requirements
- Windows 10/11
- Python 3.10 or newer
- Internet connection for the first-time package installation

## Run on Windows (VS Code or Command Prompt)

1. Extract `Movie_Recommendation_System.zip`.
2. Open the extracted `Movie_Recommendation_System` folder in VS Code.
3. Open Terminal → New Terminal.
4. Create a virtual environment:

   ```powershell
   python -m venv venv
   ```

5. Activate it:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run this once in that terminal and activate again:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\venv\Scripts\Activate.ps1
   ```

   Alternative in Command Prompt:

   ```cmd
   venv\Scripts\activate.bat
   ```

6. Install libraries:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

7. Start the website:

   ```powershell
   python app.py
   ```

8. Open this address in your browser:

   `http://127.0.0.1:5000`

9. Select a movie from the dropdown and click **Recommend**.

10. To stop the server, return to the terminal and press `Ctrl + C`.

## Project structure

```text
Movie_Recommendation_System/
├── app.py
├── recommender.py
├── requirements.txt
├── README.md
├── data/
│   ├── movies.csv
│   └── ratings.csv
├── templates/
│   ├── index.html
│   └── about.html
└── static/
    └── style.css
```

## Dataset format

`movies.csv` contains `movie_id`, `title`, `genres`, and `overview`.

`ratings.csv` contains `user_id`, `movie_id`, and `rating` (1–5).

To expand the project, replace these sample CSV files with a larger dataset while preserving the column names and valid movie IDs in the ratings file.

## Troubleshooting

- **`python` is not recognized:** install Python from the official Python website and select “Add Python to PATH” during installation.
- **`pip` is not recognized:** use `python -m pip install -r requirements.txt`.
- **ModuleNotFoundError:** activate the virtual environment and run `pip install -r requirements.txt` again.
- **Port 5000 is busy:** change the final line in `app.py` to `app.run(debug=True, port=5001)` and open `http://127.0.0.1:5001`.
- **Movie not found:** select a title from the dropdown; recommendations are limited to titles in the included CSV dataset.

## Academic note
This is an educational prototype. The collaborative component uses a small illustrative ratings matrix; meaningful personalized recommendations require a larger real user–movie ratings dataset and evaluation on held-out data.
