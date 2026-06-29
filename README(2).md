# 💪 AI Personal Trainer

An AI-powered fitness application built with **Streamlit**,
**MediaPipe**, **OpenCV**, and **Machine Learning**. The application
captures live webcam video, detects the user's body pose in real time,
and evaluates whether the exercise posture is correct using a
pre-trained machine learning model.

------------------------------------------------------------------------

# 📌 Project Overview

This project demonstrates how computer vision and machine learning can
be combined to build a real-time personal fitness assistant. The system
extracts body landmarks using MediaPipe Pose, sends them to a trained
classification model (`pose_model.pkl`), and instantly displays whether
the user's posture is correct or incorrect.

------------------------------------------------------------------------

# ✨ Features

-   Real-time webcam streaming
-   Human pose detection using MediaPipe
-   Machine Learning posture classification
-   Live Correct / Incorrect feedback
-   Streamlit-based interactive interface
-   Lightweight and easy to run

------------------------------------------------------------------------

# 🛠 Technologies Used

-   Python
-   Streamlit
-   OpenCV
-   MediaPipe
-   NumPy
-   Joblib

------------------------------------------------------------------------

# 📂 Project Structure

``` text
AI-Personal-Trainer/
│── app.py
│── pose_model.pkl
│── requirements.txt
└── README.md
```

------------------------------------------------------------------------

# ⚙ Installation

``` bash
git clone <repository-url>
cd AI-Personal-Trainer
pip install -r requirements.txt
```

------------------------------------------------------------------------

# ▶ Run the Application

``` bash
streamlit run app.py
```

The application will open in your browser and automatically access your
webcam.

------------------------------------------------------------------------

# 📖 How It Works

1.  Opens the webcam.
2.  Detects body landmarks with MediaPipe Pose.
3.  Converts landmarks into numerical features.
4.  Sends features to the trained ML model.
5.  Displays **Correct** or **Incorrect** posture in real time.

------------------------------------------------------------------------

# 📦 Required Files

-   app.py
-   pose_model.pkl
-   requirements.txt

------------------------------------------------------------------------

# 🚀 Future Improvements

-   Multiple exercise support
-   Repetition counter
-   Accuracy score
-   Exercise history
-   Voice feedback

------------------------------------------------------------------------

# 👨‍💻 Author

Created for educational purposes using Python, Machine Learning, and
Computer Vision.
