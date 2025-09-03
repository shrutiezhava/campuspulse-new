# 🎓 Campus Pulse

A smart dashboard for monitoring anonymous student sentiment trends using Streamlit.

## 🌟 Features

### Core Features
- **Anonymous Feedback Form**: Students can submit anonymous feedback with department and year selection
- **Sentiment Analysis**: Automatic sentiment analysis using VADER sentiment analyzer
- **Toxic Content Detection**: Auto-flagging of entries with profanity or toxic keywords
- **Topic Modeling**: Automatic topic extraction using TF-IDF + LDA
- **Real-time Visualizations**:
  - Sentiment distribution pie chart
  - Word cloud of frequent words
  - Weekly sentiment trend line chart
  - Department-wise sentiment leaderboard
- **Smart Alerts**: Red warning when >60% of weekly messages are negative
- **Sentiment Prediction**: Linear regression to predict next week's sentiment trend
- **Report Generation**: CSV download of weekly reports

### Admin Panel
- **Password Protection**: Simple text-based admin login
- **Complete Data Access**: View all submissions and flagged entries
- **Content Moderation**: Delete flagged entries
- **Department Karma**: Karma scoring system based on submissions and positivity
- **Advanced Analytics**: Detailed sentiment trends and year-wise analysis

### Extras
- **Encouragement Messages**: Random motivational messages for negative submissions
- **Mobile-Friendly UI**: Responsive design for all devices
- **Offline Capability**: All models work without internet connection

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone or download the files**:
   ```bash
   # Make sure you have app.py, requirements.txt, and README.md
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   streamlit run app.py
   ```

4. **Access the app**:
   - Open your browser and go to `http://localhost:8501`
   - The app will automatically open in your default browser

## 📱 Usage

### For Students
1. Navigate to "📝 Submit Feedback"
2. Enter your anonymous feedback
3. Select your department and year
4. Submit and receive instant sentiment analysis
5. Get encouragement messages for negative feedback

### For Admins
1. Navigate to "🔐 Admin Panel"
2. Enter password: `campus2024`
3. Access comprehensive analytics and moderation tools
4. View department karma scores and trends

## 📊 Data Storage

- All data is stored locally in `submissions.csv`
- No external database required
- Compatible with Streamlit Cloud free deployment
- Data fields: `text`, `department`, `year`, `timestamp`, `sentiment`, `flagged`

## 🛠️ Technical Stack

- **Frontend**: Streamlit
- **Data Processing**: Pandas, NumPy
- **Sentiment Analysis**: VADER Sentiment
- **Machine Learning**: Scikit-learn (LDA, Linear Regression)
- **Visualization**: Matplotlib, Seaborn, WordCloud
- **Storage**: CSV files

## 🔧 Customization

### Adding New Departments
Edit the `DEPARTMENTS` list in `app.py`:
```python
DEPARTMENTS = [
    "Computer Science", "Engineering", "Business", 
    "Arts & Humanities", "Sciences", "Medicine", 
    "Law", "Education", "Social Sciences", "Other",
    "Your New Department"  # Add here
]
```

### Modifying Toxic Keywords
Edit the `TOXIC_KEYWORDS` list in `app.py`:
```python
TOXIC_KEYWORDS = [
    'hate', 'kill', 'suicide', 'death', 'die',
    # Add or remove keywords as needed
]
```

### Changing Admin Password
Edit the `ADMIN_PASSWORD` constant in `app.py`:
```python
ADMIN_PASSWORD = "your_new_password"
```

## 📈 Deployment

### Local Deployment
```bash
streamlit run app.py
```

### Streamlit Cloud Deployment
1. Push your code to GitHub
2. Connect your repository to Streamlit Cloud
3. Deploy with the following settings:
   - Python version: 3.9+
   - Requirements file: `requirements.txt`
   - Main file: `app.py`

## 🔒 Privacy & Security

- All submissions are completely anonymous
- No personal information is collected
- Data is stored locally only
- Admin access is password-protected
- Toxic content is automatically flagged for review

## 🎯 Use Cases

- **Student Affairs**: Monitor campus mood and identify areas of concern
- **Academic Departments**: Track department-specific sentiment
- **Campus Administration**: Make data-driven decisions about student services
- **Mental Health Services**: Identify periods of increased stress or negative sentiment
- **Student Organizations**: Understand student needs and concerns

## 🤝 Contributing

Feel free to contribute to this project by:
- Adding new features
- Improving the UI/UX
- Enhancing the sentiment analysis
- Adding new visualizations
- Optimizing performance

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

If you encounter any issues:
1. Check that all dependencies are installed correctly
2. Ensure you're using Python 3.8 or higher
3. Verify that the CSV file has write permissions
4. Check the Streamlit documentation for troubleshooting

## 🎉 Acknowledgments

- Built with Streamlit for rapid web app development
- VADER Sentiment for accurate sentiment analysis
- Scikit-learn for machine learning capabilities
- The open-source community for excellent libraries and tools

---

**Happy monitoring! 🎓📊**
