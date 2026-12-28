
import streamlit as st
import pandas as pd
import random

# Page configuration
st.set_page_config(
    page_title="AI Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# Movie dataset
movies = [
    {
        "title": "Inception",
        "genre": "Sci-Fi",
        "rating": 8.8,
        "mood": "Mind-blowing",
        "overview": "A thief enters people's dreams to steal secrets."
    },
    {
        "title": "The Dark Knight",
        "genre": "Action",
        "rating": 9.0,
        "mood": "Dark",
        "overview": "Batman fights crime and faces the Joker."
    },
    {
        "title": "The Pursuit of Happyness",
        "genre": "Drama",
        "rating": 8.0,
        "mood": "Inspirational",
        "overview": "A father struggles to build a better life."
    },
    {
        "title": "Interstellar",
        "genre": "Sci-Fi",
        "rating": 8.7,
        "mood": "Emotional",
        "overview": "Explorers travel through space to save humanity."
    },
    {
        "title": "The Hangover",
        "genre": "Comedy",
        "rating": 7.7,
        "mood": "Funny",
        "overview": "Friends experience a crazy adventure in Las Vegas."
    },
    {
        "title": "Titanic",
        "genre": "Romance",
        "rating": 7.9,
        "mood": "Emotional",
        "overview": "A romantic story aboard the Titanic."
    },
    {
        "title": "Avengers: Endgame",
        "genre": "Action",
        "rating": 8.4,
        "mood": "Inspirational",
        "overview": "Superheroes unite to save the universe."
    },
    {
        "title": "Joker",
        "genre": "Drama",
        "rating": 8.3,
        "mood": "Dark",
        "overview": "A troubled man transforms into a criminal."
    },
    {
        "title": "Toy Story",
        "genre": "Animation",
        "rating": 8.3,
        "mood": "Funny",
        "overview": "Toys come alive when humans are away."
    },
    {
        "title": "The Martian",
        "genre": "Sci-Fi",
        "rating": 8.0,
        "mood": "Inspirational",
        "overview": "An astronaut struggles to survive on Mars."
    },
]

df = pd.DataFrame(movies)

# Sentiment analysis
def sentiment_analysis(text):
    positive_words = [
        "save", "better", "love", "adventure",
        "survive", "unite", "inspirational"
    ]

    negative_words = [
        "crime", "troubled", "struggles",
        "steal", "criminal", "dark"
    ]

    text = text.lower()

    positive = sum(word in text for word in positive_words)
    negative = sum(word in text for word in negative_words)

    if positive > negative:
        return "Positive 😊"
    elif negative > positive:
        return "Negative 😔"
    else:
        return "Neutral 😐"


# Application title
st.title("🎬 AI Movie Recommendation System")

st.write(
    "Discover movies based on your favourite genre, "
    "mood, and IMDb rating!"
)

st.divider()

# Sidebar
st.sidebar.header("⚙️ Recommendation Settings")

recommendation_type = st.sidebar.selectbox(
    "Recommendation Type",
    ["Random Recommendation", "Genre Based", "Mood Based"]
)

genre = st.sidebar.selectbox(
    "Select Genre",
    ["All"] + sorted(df["genre"].unique().tolist())
)

mood = st.sidebar.selectbox(
    "Select Mood",
    ["All"] + sorted(df["mood"].unique().tolist())
)

min_rating = st.sidebar.slider(
    "Minimum IMDb Rating",
    min_value=0.0,
    max_value=10.0,
    value=7.0,
    step=0.1
)

number = st.sidebar.slider(
    "Number of Recommendations",
    1, 10, 3
)

# Recommendation button
if st.button("🍿 Get Movie Recommendations"):

    filtered = df.copy()

    # Filter by genre
    if genre != "All":
        filtered = filtered[
            filtered["genre"] == genre
        ]

    # Filter by mood
    if mood != "All":
        filtered = filtered[
            filtered["mood"] == mood
        ]

    # Filter by IMDb rating
    filtered = filtered[
        filtered["rating"] >= min_rating
    ]

    if filtered.empty:
        st.warning("No movies found. Try changing your filters.")

    else:
        # Random recommendations
        recommendations = filtered.sample(
            n=min(number, len(filtered))
        )

        st.subheader("🍿 Your Movie Recommendations")

        for index, movie in recommendations.iterrows():

            with st.container(border=True):

                st.subheader("🎥 " + movie["title"])

                col1, col2 = st.columns(2)

                with col1:
                    st.write("**Genre:**", movie["genre"])
                    st.write("**IMDb Rating:** ⭐", movie["rating"])

                with col2:
                    st.write("**Mood:**", movie["mood"])

                    sentiment = sentiment_analysis(
                        movie["overview"]
                    )

                    st.write("**Sentiment:**", sentiment)

                st.write("**Movie Overview:**")
                st.write(movie["overview"])

        st.success(
            f"Successfully found {len(recommendations)} movies!"
        )

# Footer
st.divider()

st.caption(
    "🎬 AI Movie Recommendation System | "
    "Python + Streamlit"
)
