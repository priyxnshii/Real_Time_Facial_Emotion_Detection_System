Real-Time Facial Emotion Detection & Analytics System
📌 Project Overview

The Real-Time Facial Emotion Detection & Analytics System is a computer vision and deep learning application that identifies human emotions from live webcam video streams. The system captures video frames in real time, detects faces using OpenCV, and performs emotion classification using the DeepFace framework.

In addition to emotion recognition, the application calculates confidence scores, analyzes environmental brightness levels, and logs prediction data for further analysis. The collected data is visualized through an interactive Streamlit dashboard, enabling users to monitor emotion trends and evaluate model performance under varying lighting conditions.

This project demonstrates the integration of Computer Vision, Machine Learning, Data Analytics, and Dashboard Development into a single end-to-end solution.

🎯 Objectives
Detect human faces from a live webcam feed.
Recognize facial emotions in real time.
Display confidence scores for emotion predictions.
Analyze the effect of environmental brightness on prediction accuracy.
Store prediction data for offline analysis.
Visualize emotion trends and performance metrics through an interactive dashboard.
🚀 Key Features
Real-Time Face Detection
Captures live webcam video streams.
Detects human faces using OpenCV's Haar Cascade Classifier.
Draws bounding boxes around detected faces.
Emotion Recognition
Uses DeepFace for facial emotion analysis.
Identifies emotions such as:
Happy
Sad
Angry
Fear
Surprise
Disgust
Neutral
Confidence Scoring
Displays confidence percentages for each detected emotion.
Helps evaluate the certainty of model predictions.
Brightness Analysis
Measures environmental brightness using grayscale image intensity.
Enables analysis of how lighting conditions affect model performance.
Data Logging
Stores prediction results in CSV format.
Logs:
Timestamp
Predicted Emotion
Confidence Score
Brightness Value
Interactive Dashboard
Built using Streamlit.
Displays:
Emotion distribution
Confidence statistics
Brightness statistics
Session analytics
Data tables and visualizations
🏗️ System Architecture
Live Webcam Feed
        │
        ▼
Frame Capture (OpenCV)
        │
        ▼
Face Detection
        │
        ▼
Face Region Extraction (ROI)
        │
        ▼
Emotion Classification (DeepFace)
        │
        ├──────────────► Confidence Score
        │
        ├──────────────► Brightness Analysis
        │
        ▼
CSV Data Logging
        │
        ▼
Analytics & Visualization
        │
        ▼
Streamlit Dashboard
🛠️ Technology Stack
Category	Technologies
Programming Language	Python
Computer Vision	OpenCV
Deep Learning	DeepFace
Data Processing	Pandas
Visualization	Matplotlib
Dashboard	Streamlit
Data Storage	CSV
📂 Project Structure
Real_Time_Facial_Emotion_Detection_System/
│
├── app.py
├── analyze_emotions.py
├── dashboard.py
│
├── logs/
│   └── emotion_log.csv
│
├── screenshots/
│
├── requirements.txt
│
└── README.md
⚙️ Installation
Clone Repository
git clone https://github.com/yourusername/Real-Time-Facial-Emotion-Detection-System.git

cd Real-Time-Facial-Emotion-Detection-System
Create Virtual Environment
python -m venv venv
Activate Virtual Environment
Windows
venv\Scripts\activate
Linux / Mac
source venv/bin/activate
Install Dependencies
pip install -r requirements.txt
▶️ Running the Application
Launch Emotion Detection
python app.py

The application will:

Open the webcam
Detect faces
Predict emotions
Display confidence scores
Measure brightness levels
Save data to CSV
Run Analytics Script
python analyze_emotions.py

This script:

Reads logged data
Calculates statistics
Generates charts and visualizations
Launch Dashboard
streamlit run dashboard.py

The dashboard provides:

Emotion Distribution
Confidence Statistics
Brightness Statistics
Interactive Data Analysis
📊 Data Logged

The application stores prediction results in CSV format.

Example:

timestamp,emotion,confidence,brightness
10:15:01,happy,92.31,124.56
10:15:02,neutral,87.42,121.18
10:15:03,sad,61.55,118.27
📈 Analytics Performed
Emotion Distribution Analysis

Identifies the most frequently detected emotions during a session.

Confidence Analysis

Evaluates the reliability of emotion predictions using confidence scores.

Brightness Analysis

Studies the impact of lighting conditions on prediction accuracy and model confidence.

Trend Visualization

Provides graphical representations of:

Emotion frequency
Confidence variations
Brightness trends
Overall session statistics
🔍 Challenges Faced

During development, several practical challenges were encountered:

Lighting Variations

Changes in environmental lighting occasionally altered emotion predictions, highlighting the importance of robust preprocessing in real-world computer vision applications.

Multiple Face Detections

The Haar Cascade detector occasionally generated multiple bounding boxes for a single face, requiring parameter tuning and optimization.

Real-Time Performance

Running emotion analysis on every frame reduced performance. This was improved using frame-skipping techniques to maintain smoother real-time execution.

Data Consistency

CSV logging structure had to be refined to ensure compatibility with analytics and visualization modules.

📸 Sample Outputs
Real-Time Emotion Detection
Emotion: Happy (95.2%)
Brightness: 126.3
Dashboard Metrics
Total Predictions: 500
Average Confidence: 89.4%
Average Brightness: 124.7
Most Common Emotion: Happy
🔮 Future Enhancements
Multi-face emotion tracking
MediaPipe-based face detection
RetinaFace integration
Real-time FPS monitoring
Emotion history visualization
Custom emotion classification model using FER2013 dataset
Cloud deployment
Mobile application integration
📚 Learning Outcomes

Through this project, I gained practical experience in:

Computer Vision with OpenCV
Deep Learning-based Emotion Recognition
Real-Time Video Processing
Data Logging and Analytics
Dashboard Development with Streamlit
Performance Optimization Techniques
Model Evaluation under Real-World Conditions
👩‍💻 Author

Priyanshi Dwivedi

Electronics and Communication Engineering (ECE)
Passionate about AI/ML, Computer Vision, Full-Stack Development, and Data Analytics.
