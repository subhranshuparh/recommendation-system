import pickle
import streamlit as st
import requests


def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    try:
        response = requests.get(url, timeout=6)
        response.raise_for_status()
        data = response.json()

        poster_path = data.get('poster_path')
        if poster_path:
            poster_url = "https://image.tmdb.org/t/p/w500/" + poster_path
        # If no poster, try backdrop image
        elif data.get('backdrop_path'):
            poster_url = "https://image.tmdb.org/t/p/w500/" + data['backdrop_path']
        # If both missing, show placeholder
        else:
            poster_url = "https://via.placeholder.com/500x750.png?text=No+Image"

        # TMDb link for the movie
        movie_link = f"https://www.themoviedb.org/movie/{movie_id}"
        return poster_url, movie_link

    except Exception as e:
        print("Error fetching:", e)
        return "https://via.placeholder.com/500x750.png?text=Error", "#"

def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_movie_names = []
    recommended_movie_posters = []
    recommended_movie_links = []
    
    for i in distances[1:6]:
        movie_id = movies.iloc[i[0]].movie_id
        poster_url, movie_link = fetch_poster(movie_id)
        recommended_movie_names.append(movies.iloc[i[0]].title)
        recommended_movie_posters.append(poster_url)
        recommended_movie_links.append(movie_link)

    return recommended_movie_names, recommended_movie_posters, recommended_movie_links


# ---------------- Streamlit App ----------------
st.header('🎬 Movie Recommender System')
movies = pickle.load(open('movie_lis.pkl','rb'))
similarity = pickle.load(open('similarity.pkl','rb'))

movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

if st.button('Show Recommendation'):
    names, posters, links = recommend(selected_movie)
    cols = st.columns(5)
    for idx, col in enumerate(cols):
        with col:
            st.text(names[idx])
            st.image(posters[idx])
            st.markdown(f"[More Info]({links[idx]})", unsafe_allow_html=True)
