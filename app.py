import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import LatentDirichletAllocation
from sklearn.cluster import KMeans
from sklearn.linear_model import LinearRegression
from datetime import datetime, timedelta
import re
import random
import io
import base64
from collections import Counter
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="Campus Pulse",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .warning-box {
        background-color: #ffebee;
        border: 2px solid #f44336;
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #e8f5e8;
        border: 2px solid #4caf50;
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .metric-card {
        background-color: #f8f9fa;
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem 0;
        border-left: 4px solid #1f77b4;
    }
    .stButton > button {
        width: 100%;
        border-radius: 10px;
        height: 3rem;
        font-size: 1.1rem;
    }
    .stTextInput > div > div > input {
        border-radius: 10px;
    }
    .stSelectbox > div > div > select {
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'admin_logged_in' not in st.session_state:
    st.session_state.admin_logged_in = False

# Constants
ADMIN_PASSWORD = "campus2024"
DEPARTMENTS = [
    "Computer Science", "Engineering", "Business", "Arts & Humanities", 
    "Sciences", "Medicine", "Law", "Education", "Social Sciences", "Other"
]
YEARS = ["1st Year", "2nd Year", "3rd Year", "4th Year", "Graduate", "PhD"]

# Profanity and toxic keywords
TOXIC_KEYWORDS = [
    'hate', 'kill', 'suicide', 'death', 'die', 'stupid', 'idiot', 'dumb',
    'worthless', 'useless', 'terrible', 'awful', 'horrible', 'disgusting',
    'fuck', 'shit', 'bitch', 'ass', 'damn', 'hell', 'crap', 'piss'
]

# Encouragement messages
ENCOURAGEMENT_MESSAGES = [
    "💪 Every challenge is an opportunity to grow stronger!",
    "🌟 You're doing better than you think. Keep going!",
    "🌈 Tough times don't last, but tough people do!",
    "🎯 Focus on progress, not perfection. You've got this!",
    "💫 Your potential is limitless. Believe in yourself!",
    "🚀 Small steps lead to big changes. Keep moving forward!",
    "🌱 Growth happens outside your comfort zone. You're growing!",
    "💎 You are stronger than any obstacle in your way!",
    "🎪 Life is a journey, not a destination. Enjoy the ride!",
    "🔥 Your determination will light the way to success!"
]

def load_data():
    """Load submissions data from CSV"""
    try:
        df = pd.read_csv('submissions.csv')
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        return df
    except FileNotFoundError:
        return pd.DataFrame(columns=['text', 'department', 'year', 'timestamp', 'sentiment', 'flagged'])

def save_data(df):
    """Save submissions data to CSV"""
    df.to_csv('submissions.csv', index=False)

def analyze_sentiment(text):
    """Analyze sentiment using VADER"""
    analyzer = SentimentIntensityAnalyzer()
    scores = analyzer.polarity_scores(text)
    compound = scores['compound']
    
    if compound >= 0.05:
        return 'positive'
    elif compound <= -0.05:
        return 'negative'
    else:
        return 'neutral'

def check_toxic_content(text):
    """Check for toxic keywords"""
    text_lower = text.lower()
    toxic_count = sum(1 for word in TOXIC_KEYWORDS if word in text_lower)
    return toxic_count > 0

def perform_topic_modeling(texts, n_topics=5):
    """Perform topic modeling using TF-IDF + LDA"""
    try:
        # TF-IDF Vectorization
        vectorizer = TfidfVectorizer(
            max_features=1000,
            stop_words='english',
            ngram_range=(1, 2),
            min_df=2
        )
        
        tfidf_matrix = vectorizer.fit_transform(texts)
        
        # LDA Topic Modeling
        lda = LatentDirichletAllocation(
            n_components=min(n_topics, len(texts)),
            random_state=42,
            max_iter=10
        )
        
        lda.fit(tfidf_matrix)
        
        # Get feature names
        feature_names = vectorizer.get_feature_names_out()
        
        # Extract topics
        topics = []
        for topic_idx, topic in enumerate(lda.components_):
            top_words = [feature_names[i] for i in topic.argsort()[-10:]]
            topics.append(f"Topic {topic_idx + 1}: {', '.join(top_words)}")
        
        return topics
    except:
        # Fallback to simple word frequency
        all_words = ' '.join(texts).lower()
        words = re.findall(r'\b\w+\b', all_words)
        word_freq = Counter(words)
        common_words = [word for word, freq in word_freq.most_common(20) if len(word) > 3]
        return [f"Common themes: {', '.join(common_words[:10])}"]

def predict_sentiment_trend(df):
    """Predict sentiment trend for next week using linear regression"""
    if len(df) < 7:
        return None
    
    # Group by date and calculate daily sentiment scores
    df['date'] = df['timestamp'].dt.date
    daily_sentiment = df.groupby('date').agg({
        'sentiment': lambda x: (x == 'positive').sum() / len(x)
    }).reset_index()
    
    if len(daily_sentiment) < 3:
        return None
    
    # Create features (days from start)
    daily_sentiment['days'] = (daily_sentiment['date'] - daily_sentiment['date'].min()).dt.days
    
    # Fit linear regression
    X = daily_sentiment['days'].values.reshape(-1, 1)
    y = daily_sentiment['sentiment'].values
    
    model = LinearRegression()
    model.fit(X, y)
    
    # Predict next week
    next_week_days = np.array(range(max(daily_sentiment['days']) + 1, max(daily_sentiment['days']) + 8)).reshape(-1, 1)
    predictions = model.predict(next_week_days)
    
    return predictions.mean()

def create_wordcloud(texts, title="Word Cloud"):
    """Create word cloud visualization"""
    if not texts:
        return None
    
    # Combine all texts
    text = ' '.join(texts)
    
    # Create word cloud
    wordcloud = WordCloud(
        width=800, 
        height=400, 
        background_color='white',
        colormap='viridis',
        max_words=100
    ).generate(text)
    
    # Create plot
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis('off')
    ax.set_title(title, fontsize=16, fontweight='bold')
    
    return fig

def calculate_karma_score(df, department):
    """Calculate karma score for a department"""
    dept_data = df[df['department'] == department]
    if len(dept_data) == 0:
        return 0
    
    # Base score from number of submissions
    submission_score = min(len(dept_data) * 10, 100)
    
    # Positivity bonus
    positive_ratio = (dept_data['sentiment'] == 'positive').sum() / len(dept_data)
    positivity_bonus = positive_ratio * 50
    
    return submission_score + positivity_bonus

def main():
    # Header
    st.markdown('<h1 class="main-header">🎓 Campus Pulse</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; font-size: 1.2rem; color: #666;">Anonymous Student Sentiment Dashboard</p>', unsafe_allow_html=True)
    
    # Load data
    df = load_data()
    
    # Sidebar navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox(
        "Choose a page:",
        ["📝 Submit Feedback", "📊 Dashboard", "🔐 Admin Panel"]
    )
    
    if page == "📝 Submit Feedback":
        show_submission_form(df)
    elif page == "📊 Dashboard":
        show_dashboard(df)
    elif page == "🔐 Admin Panel":
        show_admin_panel(df)

def show_submission_form(df):
    """Display the anonymous submission form"""
    st.header("📝 Share Your Thoughts")
    st.markdown("Your feedback helps us improve campus life. All submissions are anonymous.")
    
    with st.form("submission_form"):
        # Text input
        text_input = st.text_area(
            "What's on your mind?",
            placeholder="Share your thoughts, concerns, or suggestions about campus life...",
            height=150
        )
        
        # Department and year selection
        col1, col2 = st.columns(2)
        with col1:
            department = st.selectbox("Department", DEPARTMENTS)
        with col2:
            year = st.selectbox("Year", YEARS)
        
        # Submit button
        submitted = st.form_submit_button("Submit Feedback", type="primary")
        
        if submitted:
            if text_input.strip():
                # Analyze sentiment
                sentiment = analyze_sentiment(text_input)
                
                # Check for toxic content
                flagged = check_toxic_content(text_input)
                
                # Create new row
                new_row = pd.DataFrame([{
                    'text': text_input,
                    'department': department,
                    'year': year,
                    'timestamp': datetime.now(),
                    'sentiment': sentiment,
                    'flagged': flagged
                }])
                
                # Append to dataframe
                df = pd.concat([df, new_row], ignore_index=True)
                save_data(df)
                
                # Show success message
                st.success("✅ Thank you for your feedback! Your submission has been recorded anonymously.")
                
                # Show encouragement for negative sentiment
                if sentiment == 'negative':
                    encouragement = random.choice(ENCOURAGEMENT_MESSAGES)
                    st.markdown(f'<div class="success-box">{encouragement}</div>', unsafe_allow_html=True)
            else:
                st.error("Please enter your feedback before submitting.")

def show_dashboard(df):
    """Display the main dashboard with visualizations"""
    st.header("📊 Campus Sentiment Dashboard")
    
    if df.empty:
        st.info("No submissions yet. Be the first to share your thoughts!")
        return
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Submissions", len(df))
    with col2:
        positive_ratio = (df['sentiment'] == 'positive').sum() / len(df) * 100
        st.metric("Positive Sentiment", f"{positive_ratio:.1f}%")
    with col3:
        negative_ratio = (df['sentiment'] == 'negative').sum() / len(df) * 100
        st.metric("Negative Sentiment", f"{negative_ratio:.1f}%")
    with col4:
        flagged_count = df['flagged'].sum()
        st.metric("Flagged Entries", flagged_count)
    
    # Weekly negative sentiment warning
    if len(df) > 0:
        week_ago = datetime.now() - timedelta(days=7)
        recent_df = df[df['timestamp'] >= week_ago]
        
        if len(recent_df) > 0:
            recent_negative_ratio = (recent_df['sentiment'] == 'negative').sum() / len(recent_df)
            
            if recent_negative_ratio > 0.6:
                st.markdown('<div class="warning-box">', unsafe_allow_html=True)
                st.markdown("⚠️ **Campus Alert**: Over 60% of recent submissions show negative sentiment. Consider reaching out to student support services.")
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Show negative word cloud
                negative_texts = recent_df[recent_df['sentiment'] == 'negative']['text'].tolist()
                if negative_texts:
                    fig = create_wordcloud(negative_texts, "Negative Sentiment Word Cloud (This Week)")
                    st.pyplot(fig)
    
    # Visualizations
    col1, col2 = st.columns(2)
    
    with col1:
        # Sentiment pie chart
        st.subheader("Sentiment Distribution")
        sentiment_counts = df['sentiment'].value_counts()
        fig, ax = plt.subplots(figsize=(8, 6))
        colors = ['#4CAF50', '#FF9800', '#F44336']
        ax.pie(sentiment_counts.values, labels=sentiment_counts.index, autopct='%1.1f%%', colors=colors)
        ax.set_title('Overall Sentiment Distribution')
        st.pyplot(fig)
        
        # Department sentiment leaderboard
        st.subheader("Department Sentiment Leaderboard")
        dept_sentiment = df.groupby('department').agg({
            'sentiment': lambda x: (x == 'positive').sum() / len(x) * 100
        }).sort_values('sentiment', ascending=False)
        
        fig, ax = plt.subplots(figsize=(10, 6))
        bars = ax.barh(dept_sentiment.index, dept_sentiment['sentiment'], color='skyblue')
        ax.set_xlabel('Positive Sentiment (%)')
        ax.set_title('Department-wise Positive Sentiment')
        
        # Add value labels on bars
        for i, bar in enumerate(bars):
            width = bar.get_width()
            ax.text(width + 1, bar.get_y() + bar.get_height()/2, f'{width:.1f}%', 
                   ha='left', va='center')
        
        st.pyplot(fig)
    
    with col2:
        # Weekly sentiment trend
        st.subheader("Weekly Sentiment Trend")
        df['week'] = df['timestamp'].dt.isocalendar().week
        weekly_sentiment = df.groupby('week').agg({
            'sentiment': lambda x: (x == 'positive').sum() / len(x) * 100
        }).reset_index()
        
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.plot(weekly_sentiment['week'], weekly_sentiment['sentiment'], marker='o', linewidth=2)
        ax.set_xlabel('Week')
        ax.set_ylabel('Positive Sentiment (%)')
        ax.set_title('Weekly Sentiment Trend')
        ax.grid(True, alpha=0.3)
        st.pyplot(fig)
        
        # Word cloud
        st.subheader("Most Common Words")
        all_texts = df['text'].tolist()
        fig = create_wordcloud(all_texts, "Overall Word Cloud")
        st.pyplot(fig)
    
    # Topic modeling
    st.subheader("📋 Emerging Topics")
    all_texts = df['text'].tolist()
    if all_texts:
        topics = perform_topic_modeling(all_texts)
        for topic in topics:
            st.write(f"• {topic}")
    
    # Sentiment prediction
    st.subheader("🔮 Sentiment Prediction")
    prediction = predict_sentiment_trend(df)
    if prediction is not None:
        if prediction > 0.6:
            st.success(f"📈 Next week's sentiment is predicted to be positive ({prediction:.1%})")
        elif prediction < 0.4:
            st.warning(f"📉 Next week's sentiment is predicted to be negative ({prediction:.1%})")
        else:
            st.info(f"📊 Next week's sentiment is predicted to be neutral ({prediction:.1%})")
    else:
        st.info("Need more data for sentiment prediction")
    
    # Download weekly report
    st.subheader("📥 Download Reports")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Download Weekly CSV Report"):
            week_ago = datetime.now() - timedelta(days=7)
            weekly_data = df[df['timestamp'] >= week_ago]
            
            csv = weekly_data.to_csv(index=False)
            st.download_button(
                label="Click to download",
                data=csv,
                file_name=f"campus_pulse_weekly_report_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )

def show_admin_panel(df):
    """Display the admin panel"""
    st.header("🔐 Admin Panel")
    
    # Login
    if not st.session_state.admin_logged_in:
        password = st.text_input("Enter Admin Password", type="password")
        if st.button("Login"):
            if password == ADMIN_PASSWORD:
                st.session_state.admin_logged_in = True
                st.success("✅ Admin access granted!")
                st.rerun()
            else:
                st.error("❌ Incorrect password!")
        return
    
    # Admin controls
    st.success("🔓 Admin access active")
    
    if st.button("Logout"):
        st.session_state.admin_logged_in = False
        st.rerun()
    
    # Admin tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📋 All Submissions", "🚩 Flagged Entries", "📊 Department Karma", "📈 Analytics"])
    
    with tab1:
        st.subheader("All Submissions")
        if not df.empty:
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No submissions yet.")
    
    with tab2:
        st.subheader("Flagged Entries")
        flagged_df = df[df['flagged'] == True]
        
        if not flagged_df.empty:
            st.dataframe(flagged_df, use_container_width=True)
            
            # Delete flagged entries
            if st.button("🗑️ Delete All Flagged Entries"):
                df = df[df['flagged'] == False]
                save_data(df)
                st.success("Flagged entries deleted!")
                st.rerun()
        else:
            st.info("No flagged entries found.")
    
    with tab3:
        st.subheader("Department Karma Scores")
        karma_scores = {}
        for dept in DEPARTMENTS:
            karma_scores[dept] = calculate_karma_score(df, dept)
        
        karma_df = pd.DataFrame(list(karma_scores.items()), columns=['Department', 'Karma Score'])
        karma_df = karma_df.sort_values('Karma Score', ascending=False)
        
        # Display karma scores
        for _, row in karma_df.iterrows():
            score = row['Karma Score']
            color = "🟢" if score >= 100 else "🟡" if score >= 50 else "🔴"
            st.markdown(f'{color} **{row["Department"]}**: {score:.0f} points')
        
        # Karma visualization
        fig, ax = plt.subplots(figsize=(12, 8))
        bars = ax.barh(karma_df['Department'], karma_df['Karma Score'], color='gold')
        ax.set_xlabel('Karma Score')
        ax.set_title('Department Karma Leaderboard')
        
        # Add value labels
        for i, bar in enumerate(bars):
            width = bar.get_width()
            ax.text(width + 1, bar.get_y() + bar.get_height()/2, f'{width:.0f}', 
                   ha='left', va='center')
        
        st.pyplot(fig)
    
    with tab4:
        st.subheader("Advanced Analytics")
        
        # Sentiment over time
        if not df.empty:
            df['date'] = df['timestamp'].dt.date
            daily_sentiment = df.groupby('date').agg({
                'sentiment': lambda x: (x == 'positive').sum() / len(x) * 100
            }).reset_index()
            
            fig, ax = plt.subplots(figsize=(12, 6))
            ax.plot(daily_sentiment['date'], daily_sentiment['sentiment'], marker='o')
            ax.set_xlabel('Date')
            ax.set_ylabel('Positive Sentiment (%)')
            ax.set_title('Daily Sentiment Trend')
            ax.grid(True, alpha=0.3)
            plt.xticks(rotation=45)
            st.pyplot(fig)
            
            # Year-wise sentiment
            year_sentiment = df.groupby('year').agg({
                'sentiment': lambda x: (x == 'positive').sum() / len(x) * 100
            }).sort_values('sentiment', ascending=False)
            
            fig, ax = plt.subplots(figsize=(10, 6))
            bars = ax.bar(year_sentiment.index, year_sentiment['sentiment'], color='lightcoral')
            ax.set_xlabel('Year')
            ax.set_ylabel('Positive Sentiment (%)')
            ax.set_title('Sentiment by Year')
            plt.xticks(rotation=45)
            st.pyplot(fig)

if __name__ == "__main__":
    main() 