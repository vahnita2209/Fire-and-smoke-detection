# Fire and Smoke Detection System

A real-time computer vision project that uses YOLOv8 to identify fire and smoke hazards via a webcam feed.

## Features
- **Real-time Detection**: Uses a custom-trained YOLOv8 model for high-accuracy identification.
- **Audio Alert System**: Includes a non-blocking alarm system using the Windows `winsound` API. When fire is detected, an `alarm.wav` file plays without interrupting the video feed.
- **Configurable**: Easily adjust the confidence threshold in the script to suit your environment.

## Installation

1. **Clone this repository** to your local machine.
2. **Install the dependencies**:
   Open your terminal in the project folder and run:
   ```bash
   pip install -r requirements.txt