import os
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

ROOT = os.path.dirname(os.path.abspath(__file__))

class MovieRecommender:
    def __init__(self):
        self.movies = pd.read_csv(os.path.join(ROOT, "data", "movies.csv")).fillna("")
        self.ratings = pd.read_csv(os.path.join(ROOT, "data", "ratings.csv"))
        self.movies["combined"] = (
            self.movies["genres"].astype(str).str.replace("|", " ", regex=False) + " " +
            self.movies["overview"].astype(str)
        )
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.tfidf_matrix = self.vectorizer.fit_transform(self.movies["combined"])
        self.content_similarity = cosine_similarity(self.tfidf_matrix)
        self.movie_titles = sorted(self.movies["title"].tolist())
        self.rating_matrix = self.ratings.pivot_table(
            index="user_id", columns="movie_id", values="rating"
        ).fillna(0)
        self.item_similarity = cosine_similarity(self.rating_matrix.T)
        self.movie_id_to_col = {mid: i for i, mid in enumerate(self.rating_matrix.columns)}
        self.movie_id_to_row = {mid: i for i, mid in enumerate(self.movies["movie_id"])}

    def recommend(self, title, top_n=10):
        matches = self.movies[self.movies["title"].str.casefold() == title.casefold()]
        if matches.empty:
            # Allow partial title search, but require an unambiguous match.
            partial = self.movies[self.movies["title"].str.contains(title, case=False, na=False)]
            if len(partial) == 1:
                matches = partial
            elif len(partial) > 1:
                choices = ", ".join(partial["title"].tolist()[:5])
                raise ValueError(f"Several titles match. Please select one: {choices}")
            else:
                raise ValueError("Movie not found in the dataset. Please choose a title from the list.")
        movie = matches.iloc[0]
        source_idx = self.movie_id_to_row[movie["movie_id"]]
        content_scores = self.content_similarity[source_idx]
        scores = {}
        for idx, row in self.movies.iterrows():
            if row["movie_id"] == movie["movie_id"]:
                continue
            scores[row["movie_id"]] = 0.65 * float(content_scores[idx])

        # Item-based collaborative filtering: compare rating patterns across users.
        source_id = movie["movie_id"]
        if source_id in self.movie_id_to_col:
            source_col = self.movie_id_to_col[source_id]
            for mid, col in self.movie_id_to_col.items():
                if mid == source_id:
                    continue
                collaborative = float(self.item_similarity[source_col, col])
                scores[mid] = scores.get(mid, 0) + 0.35 * collaborative

        results = self.movies[self.movies["movie_id"].isin(scores)].copy()
        results["score"] = results["movie_id"].map(scores)
        results = results.sort_values(["score", "title"], ascending=[False, True]).head(top_n)
        return [
            {"title": row["title"], "genres": row["genres"].replace("|", ", "),
             "overview": row["overview"], "score": round(float(row["score"]), 3)}
            for _, row in results.iterrows()
        ]
