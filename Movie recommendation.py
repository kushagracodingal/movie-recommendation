# Movie Recommendation System by Kushagra

# Movies and their genres
movies = {
    "The Matrix": "Action Sci-Fi",
    "Inception": "Action Sci-Fi Thriller",
    "Interstellar": "Adventure Drama Sci-Fi",
    "The Shawshank Redemption": "Drama Crime",
    "The Godfather": "Crime Drama",
    "Pulp Fiction": "Crime Drama",
    "The Dark Knight": "Action Crime Drama",
    "Toy Story": "Animation Adventure Comedy",
    "Mad Max: Fury Road": "Action Adventure",
    "The Prestige": "Drama Mystery Thriller"
}

def recommend(movie_name):
    if movie_name not in movies:
        print("Sorry, movie not found!")
        return
    
    print(f"\nYou watched: {movie_name}")
    print("Recommended movies with similar genre:\n")
    
    movie_genre = movies[movie_name].split()  # split into words
    for m, g in movies.items():
        if m != movie_name:
            # check if genres overlap
            if any(word in g for word in movie_genre):
                print("👉", m, "(", g, ")")


recommend("The Matrix")
