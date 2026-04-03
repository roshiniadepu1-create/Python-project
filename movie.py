import streamlit as st

# Page setup
st.set_page_config(page_title="Telugu Movie Recommender 🎬")

# Colorful background
st.markdown("""
<style>
.stApp {
    background: linear-gradient(270deg, 
        #ff9a9e, #fad0c4, #fbc2eb, #a6c1ee, #84fab0);
    background-size: 1000% 1000%;
    animation: gradient 12s ease infinite;
}

@keyframes gradient {
    0% {background-position: 0%}
    50% {background-position: 100%}
    100% {background-position: 0%}
}

.title {
    text-align: center;
    font-size: 40px;
    color: white;
    font-weight: bold;
}

.movie-box {
    background: rgba(255,255,255,0.2);
    padding: 20px;
    border-radius: 15px;
    margin-top: 20px;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<p class="title">🎬 Telugu Movie Recommender</p>', unsafe_allow_html=True)

# Genre selection
genre = st.selectbox("Choose Genre 🎭", 
                     ["Action", "Comedy", "Romance", "Drama"])

# Telugu movie data
movies = {
    "Action": ["baasha", "baahubali", "RRR"],
    
    "Comedy": ["F2", "Jathirathanlu", "kithakithalu"],
    
    "Romance": ["RX100", "Arjun Reddy", "Animal"],
    
    "Drama": ["Mahanati","Love Today","Couple friendly"]
}

# Button
if st.button("🎥 Recommend Movies"):
    st.markdown('<div class="movie-box">', unsafe_allow_html=True)
    st.subheader(f"Top {genre} Telugu Movies 🍿")
    
    for movie in movies[genre]:
        st.write("👉", movie)
    
    st.markdown('</div>', unsafe_allow_html=True)