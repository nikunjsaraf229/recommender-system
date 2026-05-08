from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)

# Sample movie data with genres
movies = [
    {"title": "The Shawshank Redemption", "genres": ["Drama"]},
    {"title": "The Godfather", "genres": ["Crime", "Drama"]},
    {"title": "The Dark Knight", "genres": ["Action", "Crime", "Drama"]},
    {"title": "Pulp Fiction", "genres": ["Crime", "Drama"]},
    {"title": "Forrest Gump", "genres": ["Drama", "Romance"]},
    {"title": "Inception", "genres": ["Action", "Sci-Fi", "Thriller"]},
    {"title": "The Matrix", "genres": ["Action", "Sci-Fi"]},
    {"title": "Titanic", "genres": ["Drama", "Romance"]},
    {"title": "Avatar", "genres": ["Action", "Adventure", "Sci-Fi"]},
    {"title": "Interstellar", "genres": ["Adventure", "Drama", "Sci-Fi"]}
]

@app.route('/')
def index():
    return render_template('index.html', movies=movies)

@app.route('/recommend', methods=['POST'])
def recommend():
    data = request.get_json()
    liked_titles = data.get('liked', [])
    liked_movies = [movie for movie in movies if movie['title'] in liked_titles]

    if not liked_movies:
        return jsonify({'recommendations': []})

    # Simple content-based recommendation using genre overlap
    liked_genres = set()
    for movie in liked_movies:
        liked_genres.update(movie['genres'])

    recommendations = []
    for movie in movies:
        if movie['title'] not in liked_titles:
            movie_genres = set(movie['genres'])
            similarity = len(liked_genres & movie_genres) / len(liked_genres | movie_genres) if liked_genres | movie_genres else 0
            recommendations.append({
                'title': movie['title'],
                'similarity': round(similarity * 100, 1)
            })

    # Sort by similarity descending and take top 3
    recommendations.sort(key=lambda x: x['similarity'], reverse=True)
    return jsonify({'recommendations': recommendations[:3]})

if __name__ == '__main__':
    app.run(debug=True)