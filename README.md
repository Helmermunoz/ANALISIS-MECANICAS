# ⚾ Pitcher Analysis Pro: Timing & Overlay Control

An advanced biomechanical video analytics tool built with **Python** and **Streamlit**. This application allows baseball coaches and analytics teams to perform comparative side-by-side mechanics breakdowns and overlay multi-angle pitching video captures.

---

## 🎯 Key Features

*   **Dynamic Video Synchronization:** Adjust the precise frame offset slider to align release points, foot plants, or arm slots between two separate video clips.
*   **Dual View Modes:**
    *   *Side-by-Side:* Traditional split-screen comparison layout.
    *   *Ghost Effect:* Merges both video layers with 50% opacity blend (`cv2.addWeighted`) to isolate micro-movements in delivery.
*   **AI Skeleton Overlay:** Leverages **MediaPipe Pose** to dynamically trace, draw, and project anatomical joint landmarks in real-time.
*   **Scrubbing Timeline Control:** Precision interactive seek-bar slider for frame-by-frame analysis during paused playback.

---

## 🛠️ Tech Stack

*   **Streamlit:** Core web deployment interface and reactive system states.
*   **OpenCV (cv2):** Video decoding, matrix splicing (`hconcat`), opacity blending, and rendering.
*   **MediaPipe:** Real-time markerless pose tracking and frame segmentation.

---

## 💻 Local Execution

### 1. Install Dependencies
```bash
pip install streamlit opencv-python mediapipe
```

### 2. Run the App
```bash
streamlit run YOUR_FILE_NAME.py
```
