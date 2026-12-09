from flask import Flask, render_template, request
from recommender import MovieRecommender

app = Flask(__name__)
engine = MovieRecommender()

@app.route("/", methods=["GET", "POST"])
def index():
    selected_movie = ""
    recommendations = []
    message = ""
    if request.method == "POST":
        selected_movie = request.form.get("movie", "").strip()
        try:
            recommendations = engine.recommend(selected_movie, top_n=10)
            if not recommendations:
                message = "No recommendations found. Try another movie title."
        except ValueError as exc:
            message = str(exc)
    return render_template("index.html", movies=engine.movie_titles,
                           selected_movie=selected_movie,
                           recommendations=recommendations, message=message)

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)
