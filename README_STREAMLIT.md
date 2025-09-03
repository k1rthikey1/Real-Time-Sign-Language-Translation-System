# Sign Language Recognition - Streamlit App

This is a Streamlit web application that recognizes American Sign Language (ASL) hand gestures and converts them to text and speech.

## Features

- Real-time hand gesture recognition using webcam
- Converts ASL signs to text
- Text-to-speech conversion
- Clean and intuitive user interface
- Deployable on any cloud platform that supports Streamlit

## Prerequisites

- Python 3.9 or higher
- Webcam
- Internet connection (for deployment)

## Local Development

1. Clone the repository:
```bash
git clone <your-repo-url>
cd <your-repo-name>
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the app locally:
```bash
streamlit run app.py
```

## Deployment

### Deploying to Streamlit Cloud

1. Push your code to a GitHub repository
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with your GitHub account
4. Click "New app"
5. Select your repository, branch, and main file (app.py)
6. Click "Deploy"

### Deploying to Heroku

1. Create a `Procfile`:
```
web: sh setup.sh && streamlit run app.py
```

2. Create a `setup.sh`:
```bash
mkdir -p ~/.streamlit/
echo "\
[general]\n\
email = \"\"\n\
" > ~/.streamlit/credentials.toml
echo "\
[server]\n\
headless = true\n\
enableCORS=false\n\
port = $PORT\n\
" > ~/.streamlit/config.toml
```

3. Deploy to Heroku:
```bash
heroku create your-app-name
git push heroku main
```

### Deploying to AWS

1. Create an EC2 instance
2. Install required packages:
```bash
sudo apt-get update
sudo apt-get install python3-pip
pip3 install -r requirements.txt
```

3. Run the app:
```bash
streamlit run app.py
```

## Project Structure

```
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── cnn8grps_rad1_model.h5  # Trained model
└── README_STREAMLIT.md # This file
```

## Usage

1. Open the deployed application
2. Allow camera access when prompted
3. Show hand signs in front of the camera
4. The recognized text will appear in the text area
5. Click "Speak" to hear the text
6. Click "Clear" to reset the text

## Notes

- The application works best with good lighting
- Keep your hand within the camera frame
- Make clear hand signs
- The model has 97% accuracy in normal conditions

## Troubleshooting

If you encounter any issues:

1. Check if your webcam is working
2. Ensure all dependencies are installed correctly
3. Verify that the model file is present
4. Check the browser console for any errors
5. Make sure you have a stable internet connection

## Contributing

Feel free to submit issues and enhancement requests! 