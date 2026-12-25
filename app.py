import streamlit as st

from recommender import (
    movies,
    recommend,
    recommend_by_mood,
    personalised_recommend,
    explain_recommendation
)

from semantic_search import semantic_recommend

from database import (
    initialize_database,
    save_preference,
    get_preferences,
    add_to_watchlist,
    get_watchlist,
    remove_from_watchlist
)


# PAGE CONFIGURATION

st.set_page_config(
    page_title="CINEVERSE",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="collapsed"
)


initialize_database()


# CUSTOM CSS

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600;700&family=Inter:wght@300;400;500;600&display=swap');

.stApp {
    background-color: #08090c;
    color: #eee4d0;
}

header {
    background-color: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

.block-container {
    padding-top: 2rem;
    padding-left: 5%;
    padding-right: 5%;
}

.logo {
    font-family: 'Cinzel', serif;
    font-size: 48px;
    letter-spacing: 10px;
    color: #d6b978;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #aaa394;
    letter-spacing: 5px;
    font-size: 11px;
}

.hero {
    text-align: center;
    padding-top: 65px;
    padding-bottom: 55px;
}

.hero h1 {
    font-family: 'Cinzel', serif;
    font-size: 55px;
    font-weight: 400;
    color: #eee4d0;
}

.hero p {
    color: #aaa394;
    letter-spacing: 4px;
}

h2, h3 {
    font-family: 'Cinzel', serif !important;
    color: #d6b978 !important;
}

.movie-card {
    background: #14151a;
    border: 1px solid #393124;
    border-radius: 8px;
    padding: 20px;
    margin-bottom: 15px;
}

.movie-title {
    color: #e4c98e;
    font-size: 21px;
    font-family: 'Cinzel', serif;
}

.movie-info {
    color: #aaa394;
    font-size: 14px;
}

.stButton > button {
    background-color: #b99a60;
    color: #08090c;
    border: none;
    border-radius: 3px;
    font-weight: bold;
    letter-spacing: 1px;
}

.stButton > button:hover {
    background-color: #e0c58d;
    color: #08090c;
}

.stTextInput input {
    background-color: #14151a;
    color: white;
}

hr {
    border-color: #393124;
}

</style>
""", unsafe_allow_html=True)


# DISPLAY RECOMMENDATIONS

def display_results(results, show_explanation=False):

    if results.empty:

        st.warning("No recommendations found.")

        return

    columns = st.columns(3)

    preferences = get_preferences()

    for i, (_, movie) in enumerate(results.iterrows()):

        with columns[i % 3]:

            st.markdown(
                '<div class="movie-card">',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="movie-title">{movie["title"]}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f"""
                <div class="movie-info">
                <br>
                Type: {movie["type"]}<br><br>
                Genre: {movie["genres"]}<br><br>
                Release Year: {movie["release_year"]}<br><br>
                Match Score: {movie["similarity"]}%
                </div>
                """,
                unsafe_allow_html=True
            )

            st.markdown("</div>", unsafe_allow_html=True)

            with st.expander("View Overview"):

                st.write(movie["overview"])

                if show_explanation:

                    st.info(
                        explain_recommendation(
                            movie["title"],
                            preferences
                        )
                    )


# HEADER

st.markdown("""
<div class="logo">CINEVERSE</div>

<div class="subtitle">
AN INTELLIGENT UNIVERSE OF STORIES
</div>

<div class="hero">
<h1>Beyond Genres.<br>Beyond Stories.</h1>

<p>DISCOVER YOUR NEXT UNIVERSE</p>
</div>
""", unsafe_allow_html=True)


st.markdown("---")


# NAVIGATION TABS

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Discover",
    "Mood Discovery",
    "AI Search",
    "My Taste",
    "Watchlist"
])


# TAB 1 - DISCOVER

with tab1:

    st.markdown("## Discover Your Next Story")

    st.write(
        "Find entertainment similar to your favourite titles."
    )

    selected_title = st.selectbox(
        "Choose a movie, series or anime",
        sorted(movies["title"].unique()),
        key="discover_title"
    )

    if st.button("EXPLORE RECOMMENDATIONS"):

        results = recommend(selected_title, 6)

        display_results(results)


# TAB 2 - MOOD DISCOVERY

with tab2:

    st.markdown("## Discover Through Your Mood")

    st.write(
        "Choose the experience you are looking for."
    )

    moods = [
        "Mind-Blown",
        "Dark",
        "Emotional",
        "Adventurous",
        "Curious",
        "Philosophical"
    ]

    selected_mood = st.selectbox(
        "Select your mood",
        moods
    )

    if st.button("DISCOVER MY MOOD"):

        results = recommend_by_mood(
            selected_mood,
            6
        )

        display_results(results)


# TAB 3 - AI SEARCH

with tab3:

    st.markdown("## AI-Powered Story Search")

    st.write(
        "Describe exactly what you want to watch."
    )

    query = st.text_input(
        "Your search",
        placeholder="Something like Dark but with more complicated time travel..."
    )

    if st.button("SEARCH MY UNIVERSE"):

        if query.strip():

            with st.spinner(
                "Understanding your interests..."
            ):

                results = semantic_recommend(
                    query,
                    6
                )

            display_results(results)

        else:

            st.warning("Please enter a search description.")


# TAB 4 - PERSONAL TASTE

with tab4:

    st.markdown("## Your Personal Taste Profile")

    st.write(
        "Rate titles to help CINEVERSE understand your preferences."
    )

    selected_rating_title = st.selectbox(
        "Choose a title",
        sorted(movies["title"].unique()),
        key="rating_title"
    )

    rating_choice = st.radio(
        "Your opinion",
        ["Like", "Dislike"],
        horizontal=True
    )

    if st.button("SAVE MY PREFERENCE"):

        rating_value = (
            1 if rating_choice == "Like" else -1
        )

        save_preference(
            selected_rating_title,
            rating_value
        )

        st.success("Your preference has been saved!")

    preferences = get_preferences()

    st.markdown("### Your Taste History")

    if not preferences.empty:

        st.dataframe(
            preferences,
            use_container_width=True
        )

        if st.button("GENERATE MY RECOMMENDATIONS"):

            results = personalised_recommend(
                preferences,
                6
            )

            display_results(
                results,
                show_explanation=True
            )

    else:

        st.info("Rate some titles to build your taste profile.")


# TAB 5 - WATCHLIST

with tab5:

    st.markdown("## My Watchlist")

    st.write(
        "Save your favourite titles to watch later."
    )

    selected_watchlist_title = st.selectbox(
        "Choose a title",
        sorted(movies["title"].unique()),
        key="watchlist_title"
    )

    if st.button("ADD TO WATCHLIST"):

        add_to_watchlist(
            selected_watchlist_title
        )

        st.success("Title added to your watchlist!")

    st.markdown("### Your Saved Collection")

    saved_titles = get_watchlist()

    if not saved_titles.empty:

        watchlist_details = saved_titles.merge(
            movies,
            on="title",
            how="left"
        )

        st.dataframe(
            watchlist_details[
                ["title", "type", "genres", "release_year"]
            ],
            use_container_width=True
        )

        title_to_remove = st.selectbox(
            "Choose a title to remove",
            saved_titles["title"].tolist(),
            key="remove_title"
        )

        if st.button("REMOVE FROM WATCHLIST"):

            remove_from_watchlist(
                title_to_remove
            )

            st.success("Title removed!")

            st.rerun()

    else:

        st.info("Your watchlist is empty.")


# FOOTER

st.markdown("<br><br><hr>", unsafe_allow_html=True)

st.markdown("""
<p style="
text-align:center;
color:#777;
font-size:12px;
letter-spacing:3px;
">
CINEVERSE • DISCOVER STORIES BEYOND THE ORDINARY
</p>
""", unsafe_allow_html=True)