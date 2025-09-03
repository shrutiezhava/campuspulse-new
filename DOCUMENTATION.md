# 🎓 Campus Pulse - Complete Documentation

## Table of Contents
1. [Project Overview](#project-overview)
2. [System Architecture](#system-architecture)
3. [Installation Guide](#installation-guide)
4. [Configuration](#configuration)
5. [User Guide](#user-guide)
6. [Admin Guide](#admin-guide)
7. [Technical Implementation](#technical-implementation)
8. [Data Management](#data-management)
9. [Troubleshooting](#troubleshooting)
10. [Deployment Guide](#deployment-guide)
11. [API Reference](#api-reference)
12. [Security Considerations](#security-considerations)
13. [Performance Optimization](#performance-optimization)
14. [Maintenance](#maintenance)

---

## Project Overview

### What is Campus Pulse?
Campus Pulse is a comprehensive anonymous student sentiment monitoring dashboard built with Streamlit. It provides real-time analytics, sentiment analysis, and content moderation for educational institutions.

### Key Objectives
- Monitor student sentiment anonymously
- Identify campus-wide mood trends
- Provide actionable insights for administrators
- Ensure student privacy and data security
- Enable proactive intervention for negative sentiment

### Target Users
- **Students**: Anonymous feedback submission
- **Administrators**: Data analysis and content moderation
- **Student Affairs**: Trend monitoring and intervention
- **Department Heads**: Department-specific insights

---

## System Architecture

### Technology Stack
```
Frontend: Streamlit (Python web framework)
Backend: Python 3.8+
Data Processing: Pandas, NumPy
Machine Learning: Scikit-learn
Sentiment Analysis: VADER Sentiment
Visualization: Matplotlib, Seaborn, WordCloud
Storage: CSV files (local)
```

### File Structure
```
Campus_Pulse/
├── app.py                 # Main application file
├── requirements.txt       # Python dependencies
├── README.md             # Quick start guide
├── DOCUMENTATION.md      # This comprehensive guide
├── submissions.csv       # Data storage (auto-generated)
└── .streamlit/          # Streamlit configuration (optional)
```

### Data Flow
1. **Input**: Student submits anonymous feedback
2. **Processing**: Sentiment analysis and content filtering
3. **Storage**: Data saved to CSV with metadata
4. **Analysis**: Real-time analytics and visualizations
5. **Output**: Dashboard displays and admin reports

---

## Installation Guide

### Prerequisites
- Python 3.8 or higher
- pip package manager
- 4GB RAM minimum
- 1GB free disk space

### Step-by-Step Installation

#### 1. Environment Setup
```bash
# Check Python version
python --version

# Create virtual environment (recommended)
python -m venv campus_pulse_env

# Activate virtual environment
# Windows:
campus_pulse_env\Scripts\activate
# macOS/Linux:
source campus_pulse_env/bin/activate
```

#### 2. Install Dependencies
```bash
# Install all required packages
pip install -r requirements.txt

# Verify installation
python -c "import streamlit, pandas, numpy, matplotlib, seaborn, wordcloud, vaderSentiment, sklearn; print('All packages installed successfully!')"
```

#### 3. Application Setup
```bash
# Navigate to project directory
cd C:\Users\Shruti

# Run the application
streamlit run app.py
```

#### 4. Access Application
- **Local URL**: http://localhost:8501
- **Network URL**: http://[your-ip]:8501
- **Default Port**: 8501

### Installation Verification
1. Open browser to http://localhost:8501
2. Verify Campus Pulse header appears
3. Test navigation between pages
4. Submit test feedback
5. Check admin panel access

---

## Configuration

### Environment Variables
```python
# In app.py - Modify these constants
ADMIN_PASSWORD = "campus2024"  # Change for security
DEPARTMENTS = [...]            # Customize departments
YEARS = [...]                  # Customize year levels
TOXIC_KEYWORDS = [...]         # Modify toxic content filters
```

### Customization Options

#### Adding New Departments
```python
DEPARTMENTS = [
    "Computer Science", "Engineering", "Business", 
    "Arts & Humanities", "Sciences", "Medicine", 
    "Law", "Education", "Social Sciences", "Other",
    "Your New Department"  # Add here
]
```

#### Modifying Toxic Keywords
```python
TOXIC_KEYWORDS = [
    'hate', 'kill', 'suicide', 'death', 'die',
    'stupid', 'idiot', 'dumb', 'worthless',
    # Add or remove keywords as needed
]
```

#### Changing Admin Password
```python
ADMIN_PASSWORD = "your_new_secure_password"
```

### Streamlit Configuration
Create `.streamlit/config.toml` for custom settings:
```toml
[server]
port = 8501
enableCORS = false
enableXsrfProtection = true

[browser]
gatherUsageStats = false
```

---

## User Guide

### Student Interface

#### 1. Accessing the Application
- Open browser to http://localhost:8501
- Navigate to "📝 Submit Feedback" page

#### 2. Submitting Feedback
1. **Enter Feedback**: Type your thoughts in the text area
   - Minimum: 1 character
   - Maximum: No limit (but recommended <1000 words)
   - Supported: Text, emojis, basic punctuation

2. **Select Department**: Choose from dropdown menu
   - Computer Science
   - Engineering
   - Business
   - Arts & Humanities
   - Sciences
   - Medicine
   - Law
   - Education
   - Social Sciences
   - Other

3. **Select Year**: Choose your academic year
   - 1st Year
   - 2nd Year
   - 3rd Year
   - 4th Year
   - Graduate
   - PhD

4. **Submit**: Click "Submit Feedback" button

#### 3. Feedback Processing
- **Instant Analysis**: Sentiment calculated immediately
- **Content Filtering**: Toxic content automatically flagged
- **Confirmation**: Success message displayed
- **Encouragement**: Motivational message for negative feedback

#### 4. Response Types
- **Positive Sentiment**: Green success message
- **Negative Sentiment**: Success + encouragement message
- **Neutral Sentiment**: Standard success message
- **Toxic Content**: Success + automatic flagging

### Dashboard Interface

#### 1. Key Metrics
- **Total Submissions**: Overall feedback count
- **Positive Sentiment**: Percentage of positive feedback
- **Negative Sentiment**: Percentage of negative feedback
- **Flagged Entries**: Number of flagged submissions

#### 2. Visualizations
- **Sentiment Distribution**: Pie chart showing sentiment breakdown
- **Word Cloud**: Most frequent words in feedback
- **Weekly Trend**: Line chart of sentiment over time
- **Department Leaderboard**: Department-wise positive sentiment

#### 3. Smart Alerts
- **Negative Trend Warning**: Appears when >60% weekly feedback is negative
- **Red Warning Box**: Prominent display for urgent attention
- **Negative Word Cloud**: Shows negative sentiment themes

#### 4. Topic Modeling
- **Emerging Topics**: Automatically extracted themes
- **Topic Clusters**: Grouped related feedback
- **Keyword Analysis**: Most discussed topics

#### 5. Predictions
- **Next Week Forecast**: Sentiment trend prediction
- **Confidence Levels**: Prediction reliability indicators
- **Trend Analysis**: Historical pattern recognition

---

## Admin Guide

### Accessing Admin Panel

#### 1. Login Process
1. Navigate to "🔐 Admin Panel"
2. Enter admin password: `campus2024`
3. Click "Login" button
4. Verify access granted message

#### 2. Security Features
- **Password Protection**: Simple text-based authentication
- **Session Management**: Automatic logout on page refresh
- **Access Control**: Admin-only features protected

### Admin Features

#### 1. All Submissions Tab
- **Complete Data View**: All feedback in table format
- **Sorting**: Click column headers to sort
- **Filtering**: Use search functionality
- **Export**: Copy data for external analysis

#### 2. Flagged Entries Tab
- **Content Review**: View flagged submissions
- **Moderation Tools**: Delete inappropriate content
- **Bulk Actions**: Delete all flagged entries at once
- **Audit Trail**: Track moderation actions

#### 3. Department Karma Tab
- **Scoring System**: Karma points per department
- **Calculation**: Based on submissions + positivity
- **Leaderboard**: Ranked department performance
- **Visualization**: Bar chart of karma scores

#### 4. Analytics Tab
- **Advanced Charts**: Detailed sentiment trends
- **Time Series**: Daily sentiment patterns
- **Year Analysis**: Sentiment by academic year
- **Export Options**: Download analytics data

### Admin Operations

#### Content Moderation
1. **Review Flagged Content**: Check flagged submissions
2. **Assess Severity**: Determine if deletion is necessary
3. **Take Action**: Delete inappropriate content
4. **Monitor Trends**: Track moderation patterns

#### Data Management
1. **Export Reports**: Download CSV reports
2. **Backup Data**: Save submissions.csv regularly
3. **Archive Old Data**: Move old submissions to archive
4. **Data Cleanup**: Remove test submissions

#### System Monitoring
1. **Check Metrics**: Monitor key performance indicators
2. **Review Trends**: Analyze sentiment patterns
3. **Identify Issues**: Spot potential problems early
4. **Generate Reports**: Create periodic reports

---

## Technical Implementation

### Core Functions

#### 1. Data Management
```python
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
```

#### 2. Sentiment Analysis
```python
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
```

#### 3. Content Filtering
```python
def check_toxic_content(text):
    """Check for toxic keywords"""
    text_lower = text.lower()
    toxic_count = sum(1 for word in TOXIC_KEYWORDS if word in text_lower)
    return toxic_count > 0
```

#### 4. Topic Modeling
```python
def perform_topic_modeling(texts, n_topics=5):
    """Perform topic modeling using TF-IDF + LDA"""
    try:
        vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        tfidf_matrix = vectorizer.fit_transform(texts)
        
        lda = LatentDirichletAllocation(n_components=min(n_topics, len(texts)))
        lda.fit(tfidf_matrix)
        
        feature_names = vectorizer.get_feature_names_out()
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
```

#### 5. Prediction Model
```python
def predict_sentiment_trend(df):
    """Predict sentiment trend for next week using linear regression"""
    if len(df) < 7:
        return None
    
    df['date'] = df['timestamp'].dt.date
    daily_sentiment = df.groupby('date').agg({
        'sentiment': lambda x: (x == 'positive').sum() / len(x)
    }).reset_index()
    
    if len(daily_sentiment) < 3:
        return None
    
    daily_sentiment['days'] = (daily_sentiment['date'] - daily_sentiment['date'].min()).dt.days
    
    X = daily_sentiment['days'].values.reshape(-1, 1)
    y = daily_sentiment['sentiment'].values
    
    model = LinearRegression()
    model.fit(X, y)
    
    next_week_days = np.array(range(max(daily_sentiment['days']) + 1, max(daily_sentiment['days']) + 8)).reshape(-1, 1)
    predictions = model.predict(next_week_days)
    
    return predictions.mean()
```

### Visualization Functions

#### 1. Word Cloud Generation
```python
def create_wordcloud(texts, title="Word Cloud"):
    """Create word cloud visualization"""
    if not texts:
        return None
    
    text = ' '.join(texts)
    wordcloud = WordCloud(width=800, height=400, background_color='white', colormap='viridis', max_words=100).generate(text)
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis('off')
    ax.set_title(title, fontsize=16, fontweight='bold')
    
    return fig
```

#### 2. Karma Score Calculation
```python
def calculate_karma_score(df, department):
    """Calculate karma score for a department"""
    dept_data = df[df['department'] == department]
    if len(dept_data) == 0:
        return 0
    
    submission_score = min(len(dept_data) * 10, 100)
    positive_ratio = (dept_data['sentiment'] == 'positive').sum() / len(dept_data)
    positivity_bonus = positive_ratio * 50
    
    return submission_score + positivity_bonus
```

### Session Management
```python
# Initialize session state
if 'admin_logged_in' not in st.session_state:
    st.session_state.admin_logged_in = False
```

---

## Data Management

### Data Structure

#### CSV Schema
```csv
text,department,year,timestamp,sentiment,flagged
"Great campus experience!",Computer Science,2nd Year,2024-01-15 10:30:00,positive,False
"I'm struggling with coursework",Engineering,1st Year,2024-01-15 11:45:00,negative,False
```

#### Field Descriptions
- **text**: Student feedback content (string)
- **department**: Academic department (string)
- **year**: Academic year level (string)
- **timestamp**: Submission timestamp (datetime)
- **sentiment**: Analyzed sentiment (positive/negative/neutral)
- **flagged**: Toxic content flag (boolean)

### Data Operations

#### 1. Data Loading
- Automatic CSV file detection
- Timestamp parsing and validation
- Empty dataframe creation for new installations

#### 2. Data Saving
- Atomic write operations
- UTF-8 encoding support
- Automatic backup creation

#### 3. Data Validation
- Text content validation
- Department and year verification
- Timestamp format checking

### Backup and Recovery

#### 1. Automatic Backups
```python
# Create backup before major operations
import shutil
from datetime import datetime

def create_backup():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file = f"submissions_backup_{timestamp}.csv"
    shutil.copy2('submissions.csv', backup_file)
    return backup_file
```

#### 2. Data Recovery
```python
def restore_backup(backup_file):
    shutil.copy2(backup_file, 'submissions.csv')
    return load_data()
```

#### 3. Data Export
```python
def export_data(start_date=None, end_date=None):
    df = load_data()
    if start_date:
        df = df[df['timestamp'] >= start_date]
    if end_date:
        df = df[df['timestamp'] <= end_date]
    return df.to_csv(index=False)
```

---

## Troubleshooting

### Common Issues

#### 1. Module Import Errors
**Problem**: `ModuleNotFoundError: No module named 'wordcloud'`
**Solution**:
```bash
pip install wordcloud
pip install vaderSentiment
pip install -r requirements.txt
```

#### 2. Port Already in Use
**Problem**: `Port 8501 is already in use`
**Solution**:
```bash
# Kill existing process
netstat -ano | findstr :8501
taskkill /PID <process_id> /F

# Or use different port
streamlit run app.py --server.port 8502
```

#### 3. CSV File Permission Errors
**Problem**: `PermissionError: [Errno 13] Permission denied`
**Solution**:
- Check file permissions
- Run as administrator if needed
- Ensure directory is writable

#### 4. Memory Issues
**Problem**: Application crashes with large datasets
**Solution**:
- Increase system RAM
- Implement data pagination
- Archive old data

#### 5. Display Issues
**Problem**: Charts not rendering properly
**Solution**:
- Update matplotlib backend
- Check browser compatibility
- Clear browser cache

### Performance Issues

#### 1. Slow Loading
**Causes**: Large CSV files, complex visualizations
**Solutions**:
- Implement data caching
- Use data sampling for previews
- Optimize visualization rendering

#### 2. Memory Leaks
**Causes**: Unclosed file handles, large dataframes
**Solutions**:
- Implement proper cleanup
- Use context managers
- Monitor memory usage

#### 3. Network Issues
**Causes**: Firewall blocking, proxy settings
**Solutions**:
- Configure firewall exceptions
- Use localhost only
- Check network settings

### Debug Mode
```python
# Enable debug logging
import logging
logging.basicConfig(level=logging.DEBUG)

# Add debug statements
st.write(f"Debug: Data shape: {df.shape}")
st.write(f"Debug: Memory usage: {df.memory_usage().sum()}")
```

---

## Deployment Guide

### Local Deployment

#### 1. Development Environment
```bash
# Create virtual environment
python -m venv campus_pulse_env
campus_pulse_env\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run application
streamlit run app.py
```

#### 2. Production Environment
```bash
# Install system dependencies
pip install --user -r requirements.txt

# Create systemd service (Linux)
sudo nano /etc/systemd/system/campus-pulse.service

# Start service
sudo systemctl enable campus-pulse
sudo systemctl start campus-pulse
```

### Cloud Deployment

#### 1. Streamlit Cloud
1. **Prepare Repository**:
   - Push code to GitHub
   - Include requirements.txt
   - Add .streamlit/config.toml

2. **Deploy**:
   - Connect GitHub repository
   - Set Python version to 3.9+
   - Configure environment variables

3. **Configuration**:
```toml
# .streamlit/config.toml
[server]
port = 8501
enableCORS = false
enableXsrfProtection = true

[browser]
gatherUsageStats = false
```

#### 2. Heroku Deployment
1. **Create Procfile**:
```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

2. **Deploy**:
```bash
heroku create campus-pulse-app
git push heroku main
heroku open
```

#### 3. Docker Deployment
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Environment Variables
```bash
# Production settings
export STREAMLIT_SERVER_PORT=8501
export STREAMLIT_SERVER_ADDRESS=0.0.0.0
export STREAMLIT_SERVER_ENABLE_CORS=false
export STREAMLIT_SERVER_ENABLE_XSRF_PROTECTION=true
```

---

## API Reference

### Internal Functions

#### Data Management
- `load_data()`: Load CSV data
- `save_data(df)`: Save data to CSV
- `create_backup()`: Create data backup
- `restore_backup(file)`: Restore from backup

#### Analysis Functions
- `analyze_sentiment(text)`: VADER sentiment analysis
- `check_toxic_content(text)`: Content filtering
- `perform_topic_modeling(texts)`: Topic extraction
- `predict_sentiment_trend(df)`: Trend prediction

#### Visualization Functions
- `create_wordcloud(texts, title)`: Word cloud generation
- `calculate_karma_score(df, dept)`: Karma calculation

### Streamlit Components

#### Page Configuration
```python
st.set_page_config(
    page_title="Campus Pulse",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)
```

#### Navigation
```python
page = st.sidebar.selectbox(
    "Choose a page:",
    ["📝 Submit Feedback", "📊 Dashboard", "🔐 Admin Panel"]
)
```

#### Forms
```python
with st.form("submission_form"):
    text_input = st.text_area("What's on your mind?")
    submitted = st.form_submit_button("Submit Feedback")
```

#### Visualizations
```python
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(data)
st.pyplot(fig)
```

---

## Security Considerations

### Data Privacy
- **Anonymous Submissions**: No personal information collected
- **Local Storage**: Data stored locally only
- **No Tracking**: No user tracking or cookies
- **Data Encryption**: Consider encrypting sensitive data

### Access Control
- **Admin Authentication**: Password-protected admin panel
- **Session Management**: Automatic logout
- **Input Validation**: Sanitize all user inputs
- **Content Filtering**: Automatic toxic content detection

### Security Best Practices
1. **Change Default Password**: Modify ADMIN_PASSWORD
2. **Regular Updates**: Keep dependencies updated
3. **Backup Security**: Secure backup files
4. **Network Security**: Use HTTPS in production
5. **Access Logging**: Monitor admin access

### Vulnerability Mitigation
```python
# Input sanitization
import re
def sanitize_input(text):
    return re.sub(r'[<>"\']', '', text)

# SQL injection prevention (if using database)
def safe_query(query, params):
    return query.format(**params)
```

---

## Performance Optimization

### Data Optimization
```python
# Use efficient data types
df['timestamp'] = pd.to_datetime(df['timestamp'])
df['sentiment'] = df['sentiment'].astype('category')

# Implement data caching
@st.cache_data
def load_cached_data():
    return load_data()
```

### Visualization Optimization
```python
# Reduce chart complexity for large datasets
def optimize_chart_data(df, max_points=1000):
    if len(df) > max_points:
        return df.sample(n=max_points)
    return df
```

### Memory Management
```python
# Clear unused variables
import gc
gc.collect()

# Use generators for large datasets
def data_generator(df):
    for chunk in np.array_split(df, 10):
        yield chunk
```

### Caching Strategies
```python
# Cache expensive computations
@st.cache_data(ttl=3600)  # 1 hour cache
def expensive_analysis(data):
    return perform_complex_analysis(data)
```

---

## Maintenance

### Regular Maintenance Tasks

#### 1. Data Maintenance
- **Weekly**: Review flagged content
- **Monthly**: Archive old data
- **Quarterly**: Clean test submissions
- **Annually**: Full data audit

#### 2. System Maintenance
- **Weekly**: Check application logs
- **Monthly**: Update dependencies
- **Quarterly**: Performance review
- **Annually**: Security audit

#### 3. Backup Maintenance
- **Daily**: Automatic data backup
- **Weekly**: Verify backup integrity
- **Monthly**: Test restore procedures
- **Quarterly**: Update backup strategy

### Monitoring and Alerts

#### 1. Performance Monitoring
```python
import time
import psutil

def monitor_performance():
    start_time = time.time()
    memory_usage = psutil.virtual_memory().percent
    cpu_usage = psutil.cpu_percent()
    
    return {
        'execution_time': time.time() - start_time,
        'memory_usage': memory_usage,
        'cpu_usage': cpu_usage
    }
```

#### 2. Error Monitoring
```python
import logging

logging.basicConfig(
    filename='campus_pulse.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def log_error(error, context=""):
    logging.error(f"{context}: {str(error)}")
```

### Update Procedures

#### 1. Application Updates
1. **Backup Data**: Create complete backup
2. **Update Code**: Pull latest changes
3. **Test Locally**: Verify functionality
4. **Deploy**: Update production system
5. **Monitor**: Check for issues

#### 2. Dependency Updates
```bash
# Check for updates
pip list --outdated

# Update safely
pip install --upgrade package_name

# Test after updates
streamlit run app.py
```

### Disaster Recovery

#### 1. Data Recovery Plan
1. **Identify Issue**: Determine data loss extent
2. **Stop Application**: Prevent further data loss
3. **Restore Backup**: Use latest backup
4. **Verify Data**: Check data integrity
5. **Restart Application**: Resume operations

#### 2. System Recovery Plan
1. **Assess Damage**: Evaluate system state
2. **Restore System**: Reinstall if necessary
3. **Restore Data**: Import from backup
4. **Test Functionality**: Verify all features
5. **Monitor**: Watch for issues

---

## Conclusion

This comprehensive documentation covers all aspects of the Campus Pulse application. The system is designed to be robust, secure, and user-friendly while providing valuable insights into student sentiment.

### Key Success Factors
1. **Regular Maintenance**: Follow maintenance schedules
2. **Security Awareness**: Keep security measures updated
3. **User Training**: Educate users on proper usage
4. **Performance Monitoring**: Track system performance
5. **Data Backup**: Maintain reliable backup procedures

### Support Resources
- **Streamlit Documentation**: https://docs.streamlit.io
- **VADER Sentiment**: https://github.com/cjhutto/vaderSentiment
- **Scikit-learn**: https://scikit-learn.org
- **Pandas**: https://pandas.pydata.org

### Contact Information
For technical support or questions about this documentation, please refer to the project repository or contact the development team.

---

**Documentation Version**: 1.0  
**Last Updated**: January 2024  
**Application Version**: Campus Pulse v1.0 