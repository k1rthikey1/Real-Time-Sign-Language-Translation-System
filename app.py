import streamlit as st
import cv2
import numpy as np
from PIL import Image
import mediapipe as mp
from cvzone.HandTrackingModule import HandDetector
from keras.models import load_model
import pyttsx3
import tempfile
import os
import time

# Set page config
st.set_page_config(
    page_title="Sign Language Recognition",
    page_icon="🤟",
    layout="wide"
)

# Initialize session state
if 'text' not in st.session_state:
    st.session_state.text = ""
if 'suggestions' not in st.session_state:
    st.session_state.suggestions = []

# Load the model
@st.cache_resource
def load_sign_language_model():
    return load_model('cnn8grps_rad1_model.h5')

# Initialize text-to-speech engine
@st.cache_resource
def init_tts():
    engine = pyttsx3.init()
    engine.setProperty("rate", 100)
    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[0].id)
    return engine

# Initialize hand detector
@st.cache_resource
def init_hand_detector():
    return HandDetector(maxHands=1)

def process_frame(frame, hand_detector, model):
    try:
        # Flip the frame horizontally
        frame = cv2.flip(frame, 1)
        
        # Find hands in the frame
        hands, _ = hand_detector.findHands(frame, draw=False, flipType=True)
        
        if hands:
            hand = hands[0]  # Get the first hand detected
            
            # Create a white background
            white = np.ones((400, 400, 3), dtype=np.uint8) * 255
            
            # Get landmarks
            lmList = hand["lmList"]
            bbox = hand["bbox"]
            
            # Draw connections
            connections = [
                (0, 1), (1, 2), (2, 3), (3, 4),  # Thumb
                (0, 5), (5, 6), (6, 7), (7, 8),  # Index
                (0, 9), (9, 10), (10, 11), (11, 12),  # Middle
                (0, 13), (13, 14), (14, 15), (15, 16),  # Ring
                (0, 17), (17, 18), (18, 19), (19, 20),  # Pinky
                (0, 5), (5, 9), (9, 13), (13, 17)  # Palm connections
            ]
            
            # Draw the connections
            for connection in connections:
                start_point = lmList[connection[0]]
                end_point = lmList[connection[1]]
                cv2.line(white, 
                        (start_point[0] + 100, start_point[1] + 100),
                        (end_point[0] + 100, end_point[1] + 100),
                        (0, 255, 0), 2)
            
            # Draw the points
            for point in lmList:
                cv2.circle(white, (point[0] + 100, point[1] + 100), 2, (0, 0, 255), -1)
            
            # Prepare image for prediction
            img = cv2.resize(white, (64, 64))
            img = img / 255.0
            img = np.expand_dims(img, axis=0)  # Add batch dimension
            
            # Make prediction
            prediction = model.predict(img)
            predicted_class = np.argmax(prediction[0])
            
            # Map prediction to letter
            letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            predicted_letter = letters[predicted_class]
            
            return frame, white, predicted_letter
        
        return frame, None, None
    except Exception as e:
        st.error(f"Error processing frame: {str(e)}")
        return frame, None, None

def main():
    st.title("🤟 Sign Language Recognition")
    
    # Load resources
    model = load_sign_language_model()
    hand_detector = init_hand_detector()
    tts_engine = init_tts()
    
    # Create two columns
    col1, col2 = st.columns(2)
    
    with col1:
        st.header("Live Camera Feed")
        
        # Initialize video capture
        cap = cv2.VideoCapture(0)
        
        # Create a placeholder for the video feed
        video_placeholder = st.empty()
        
        # Create a placeholder for the hand image
        hand_placeholder = st.empty()
        
        # Add a stop button
        stop_button = st.button("Stop")
        
        while cap.isOpened() and not stop_button:
            ret, frame = cap.read()
            if not ret:
                break
                
            # Process the frame
            processed_frame, hand_image, predicted_letter = process_frame(frame, hand_detector, model)
            
            # Display the processed frame
            video_placeholder.image(processed_frame, channels="BGR", use_container_width=True)
            
            if hand_image is not None:
                # Display the hand image
                hand_placeholder.image(hand_image, channels="BGR", use_container_width=True)
                
                # Update the text
                if predicted_letter:
                    st.session_state.text += predicted_letter
                    time.sleep(0.5)  # Add a small delay to prevent rapid letter addition
        
        # Release the video capture
        cap.release()
    
    with col2:
        st.header("Recognized Text")
        # Display the current text
        st.text_area("Text", st.session_state.text, height=100)
        
        # Add buttons
        col2_1, col2_2 = st.columns(2)
        
        with col2_1:
            if st.button("Speak"):
                if st.session_state.text:
                    tts_engine.say(st.session_state.text)
                    tts_engine.runAndWait()
        
        with col2_2:
            if st.button("Clear"):
                st.session_state.text = ""
                st.session_state.suggestions = []
                st.experimental_rerun()

if __name__ == "__main__":
    main() 