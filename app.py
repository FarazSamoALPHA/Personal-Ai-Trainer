import streamlit as st
import cv2
import mediapipe as mp
import numpy as np
import joblib

st.set_page_config(page_title="AI Personal Trainer", layout="wide")

st.markdown("<h1 style='text-align:center; color:tomato;'>💪 AI Personal Trainer</h1>", unsafe_allow_html=True)

model = joblib.load("pose_model.pkl")
mp_pose = mp.solutions.pose
pose = mp_pose.Pose()
mp_drawing = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)
frame_placeholder = st.empty()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = pose.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    if results.pose_landmarks:
        landmarks = np.array([[lm.x, lm.y, lm.z] for lm in results.pose_landmarks.landmark]).flatten()
        pred = model.predict([landmarks])[0]
        status = "✅ Correct" if pred == 1 else "❌ Incorrect"
        color = (0,255,0) if pred == 1 else (0,0,255)

        cv2.putText(frame, status, (30,50), cv2.FONT_HERSHEY_SIMPLEX, 1.2, color, 3)
        mp_drawing.draw_landmarks(frame, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

    frame_placeholder.image(frame, channels="BGR")

cap.release()
