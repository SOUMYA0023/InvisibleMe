# InvisibleMe - Real-time Invisibility Cloak Effect

This project implements a real-time invisibility cloak effect using computer vision techniques. When a specific colored cloth (like blue) is placed in front of the webcam, the person holding it becomes "invisible" by replacing the cloth-covered area with a static background.

## Features

- Real-time invisibility effect using OpenCV
- Background capture with countdown timer
- Color-based masking for invisibility effect
- Morphological transformations for smooth edges
- GUI version with color calibration sliders
- Configurable color ranges
- Simple controls with keyboard shortcuts

## Prerequisites

- Python 3.11+
- Webcam (built-in or external)
- Blue cloth (or any solid colored cloth)

## Installation

1. Clone or download this repository:
   ```
   git clone <repository-url>
   cd InvisibleMe
   ```

2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Project Structure

```
InvisibleMe/
├── invisible_cloak.py       # Core invisibility cloak implementation
├── invisible_cloak_gui.py   # GUI version with color calibration
├── requirements.txt         # Python package dependencies
└── README.md               # This file
```

## Usage

### Basic Version

To run the basic version of the invisibility cloak:

```bash
python invisible_cloak.py
```

**Steps to use:**
1. Run the script
2. Move away from the camera during the 3-second countdown
3. Come back with a blue cloth in hand
4. Watch yourself become invisible!
5. Press 'q' to quit

### GUI Version

To run the GUI version with color calibration:

```bash
python invisible_cloak_gui.py
```

**Features:**
- Adjustable HSV sliders for color calibration
- Start/Stop camera controls
- Configurable background capture countdown
- Real-time preview of original, masked, and invisibility views

**Steps to use:**
1. Adjust the HSV sliders to match your cloth color
2. Click "Start Camera"
3. Click "Capture Background" and move away during countdown
4. Return with your colored cloth
5. Press 'q' or click "Stop Camera" to exit

## How It Works

### Technical Overview

1. **Background Capture**: At the start, the program captures a static background image without the person.

2. **Color Detection**: The program converts each frame to HSV color space and creates a mask for the selected color range (blue by default).

3. **Morphological Transformations**: To improve the quality of the mask, we apply:
   - Erosion: Removes small white noise
   - Dilation: Restores the size of the detected object
   - Opening: Removes noise
   - Closing: Closes small holes

4. **Invisibility Effect**: 
   - The mask identifies pixels belonging to the colored cloth
   - Those pixels are replaced with corresponding pixels from the background
   - The rest of the image remains unchanged

5. **Real-time Display**: The processed frames are displayed in real-time, creating the invisibility effect.

### Color Calibration

The default color range for blue is:
- Lower HSV: [94, 80, 2]
- Upper HSV: [126, 255, 255]

These values can be adjusted in the GUI version using sliders or modified in the code for different colored cloths.

## Performance Optimization

- Maintains frame rate above 20 FPS on most systems
- Efficient morphological operations for smooth masks
- Minimal computational overhead for real-time processing

## Troubleshooting

1. **Camera not working**: 
   - Check if another application is using the camera
   - Ensure your system has proper camera permissions

2. **Poor invisibility effect**:
   - Adjust lighting conditions (avoid shadows)
   - Fine-tune HSV values to match your cloth color exactly
   - Ensure the cloth color is uniform and well-lit

3. **Background capture issues**:
   - Stay completely out of frame during background capture
   - Ensure the background remains static throughout use

## Customization

### Changing Cloth Color

To use a different colored cloth:
1. Run the GUI version
2. Adjust HSV sliders to match your cloth color
3. Note the values and update them in the basic version if needed

### Modifying HSV Values in Code

In `invisible_cloak.py`, modify these lines:
```python
self.lower_blue = np.array([94, 80, 2])    # Change these values
self.upper_blue = np.array([126, 255, 255]) # Change these values
```

### Adjusting Countdown Time

Change the `countdown_time` variable in either version to modify the background capture delay.

## Dependencies

- **OpenCV-Python**: For computer vision operations
- **NumPy**: For numerical computations
- **Tkinter**: For GUI elements (usually comes with Python)
- **imutils**: For additional convenience functions

## License

This project is open source and available under the MIT License.

## Author

Created as a mini capstone project demonstrating computer vision techniques with Python and OpenCV.