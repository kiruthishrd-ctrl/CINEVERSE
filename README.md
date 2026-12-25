#NAME-KIRUTHISH K V #REG NO-25BCE0262
# CINEVERSE
# 🎬 Cineverse – AI-Powered Personalised Entertainment Discovery Platform

Cineverse is an AI-powered entertainment recommendation platform designed to make discovering movies and web series smarter and easier. It uses machine learning and natural language processing techniques to provide personalised recommendations based on content similarity and user moods.

With an interactive, dark cinematic interface, Cineverse transforms entertainment discovery into a personalised experience.

## ✨ Features

- **Content-Based Recommendations:** Recommends movies and shows based on genres, descriptions, cast, directors, and keywords.
- **Mood-Based Discovery:** Discover entertainment based on different moods, such as Dark, Emotional, Adventurous, Mind-Blown, Curious, and Philosophical.
- **AI-Powered Similarity Matching:** Uses TF-IDF Vectorization and Cosine Similarity to identify similar entertainment titles.
- **Personalised Suggestions:** Provides six relevant recommendations based on the selected title.
- **Interactive Interface:** A modern, dark-themed cinematic interface built using Streamlit.
- **Detailed Information:** Displays movie and series overviews to help users explore recommendations.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application development |
| Pandas | Dataset handling and processing |
| Scikit-learn | Machine learning and similarity calculations |
| TF-IDF Vectorization | Text feature extraction |
| Cosine Similarity | Measuring content similarity |
| HTML & CSS | Custom interface styling |
| CSV | Entertainment dataset storage |
| Git & GitHub | Version control and project hosting |

## ⚙️ How It Works

Cineverse uses a Content-Based Filtering approach.

1. **Dataset Processing:** Loads and processes entertainment information using Pandas.
2. **Text Feature Extraction:** Combines title information, genres, overview, cast, director, and keywords.
3. **TF-IDF Vectorization:** Converts textual information into numerical feature vectors.
4. **Similarity Calculation:** Uses Cosine Similarity to calculate how closely different titles are related.
5. **Recommendation Generation:** Identifies and displays the six most relevant recommendations.
6. **Mood-Based Discovery:** Converts predefined mood descriptions into vectors and matches them against entertainment titles to generate mood-based suggestions.

## 📂 Project Structure

```text
Cineverse/
│
├── app.py
├── cineverse_dataset.csv
├── requirements.txt
├── README.md
│
├── images/
│
└── assets/
```

## 🚀 Installation and Setup

**Step 1: Clone the Repository**

```bash
git clone https://github.com/YOUR_USERNAME/Cineverse.git
```

**Step 2: Navigate to the Project Folder**

```bash
cd Cineverse
```

**Step 3: Install Dependencies**

```bash
pip install -r requirements.txt
```

**Step 4: Run the Application**

```bash
streamlit run app.py
```

**Step 5: Open in Browser**

The application will automatically open in your browser. If it doesn't, visit:

```text
http://localhost:8501
```

## 📊 Dataset Information

- Contains approximately 1,000 entertainment titles.
- Includes movies and television series.
- Contains 9 entertainment categories.
- Includes title, type, genres, overview, cast, director, and keywords.
- Covers titles from 1922 to 2025.

## 🔮 Future Improvements

- Integrating advanced hybrid recommendation techniques.
- Adding user profiles and recommendation history.
- Incorporating real-time movie information through APIs.
- Improving recommendation accuracy using advanced machine learning models.
- Adding user ratings and feedback-based recommendations.

## 👨‍💻 Project Objective

The main objective of Cineverse is to demonstrate how machine learning and natural language processing can improve entertainment discovery through intelligent, content-aware and mood-based recommendations.

---

**Cineverse – Discover Beyond Your Mood. Explore Beyond Your Screen.** 🎬
