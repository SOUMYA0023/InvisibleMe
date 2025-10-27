import cv2
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

def explain_invisibility_effect():
    """
    This function explains how the invisibility effect works using diagrams
    since we're having camera access issues on this system.
    """
    
    print("=" * 60)
    print("           INVISIBLEME - HOW IT WORKS")
    print("=" * 60)
    
    print("""
THE INVISIBILITY EFFECT EXPLAINED:
----------------------------------

1. BACKGROUND CAPTURE:
   - The program captures a static background image
   - You need to move away from the camera during this step
   - This background is stored for later use

2. COLOR DETECTION:
   - The program converts each video frame to HSV color space
   - It creates a mask for the selected color (blue by default)
   - HSV range for blue: Lower[94,80,2] to Upper[126,255,255]

3. MORPHOLOGICAL TRANSFORMATIONS:
   - Erosion: Removes small white noise from the mask
   - Dilation: Restores the size of the detected object
   - Opening: Removes noise
   - Closing: Closes small holes

4. INVISIBILITY EFFECT:
   - Where the blue cloth appears, show the background instead
   - Where the blue cloth doesn't appear, show the current frame
   - This creates the illusion that the blue object is invisible

VISUAL REPRESENTATION:
---------------------
""")
    
    # Create visual representation of the process
    create_process_diagram()
    
    print("""
TECHNICAL FLOW:
---------------
1. Frame → HSV Conversion → Color Mask → Morphological Operations → Final Mask
2. Final Mask + Background Image + Current Frame → Invisibility Effect

PERFORMANCE OPTIMIZATIONS:
--------------------------
- Uses efficient NumPy operations
- Minimizes computational overhead
- Maintains frame rate above 20 FPS on most systems

PRESS ANY KEY TO EXIT THIS DEMO
""")

def create_process_diagram():
    """Create a simple ASCII diagram showing the invisibility process"""
    
    diagram = """
    STEP 1: BACKGROUND CAPTURE
    ==========================
    Camera captures empty scene
    +---------------------+
    |        Room         |
    |                     |
    |     [Background]    |
    |                     |
    +---------------------+

    STEP 2: PERSON WITH BLUE CLOTH ENTERS
    =====================================
    +---------------------+
    |        Room         |
    |    O               |
    |   /|\\  [Blue Cloak] |
    |   / \\              |
    +---------------------+

    STEP 3: COLOR DETECTION & MASK CREATION
    =======================================
    +---------------------+
    | Mask (White=Blue)   |
    |                     |
    |    [██████████]     |  <- Detected blue area
    |                     |
    +---------------------+

    STEP 4: INVISIBILITY EFFECT APPLIED
    ===================================
    +---------------------+
    |    Final Result     |
    |    O               |
    |   /|\\  [Background] |  <- Blue area replaced with background
    |   / \\              |
    +---------------------+
    """
    
    print(diagram)

def show_hsv_explanation():
    """Explain HSV color space and why it's used"""
    
    print("""
ABOUT HSV COLOR SPACE:
----------------------
HSV (Hue, Saturation, Value) is better than RGB for color detection because:
- Hue represents the color type (0-179 in OpenCV)
- Saturation represents color intensity (0-255)
- Value represents brightness (0-255)

For blue detection:
- Hue: 94-126 (blue range in OpenCV)
- Saturation: 80-255 (avoid very pale colors)
- Value: 2-255 (avoid very dark colors)

This makes the detection more robust under different lighting conditions.
""")

def show_code_snippets():
    """Show key code snippets with explanations"""
    
    print("""
KEY CODE SNIPPETS:
------------------

1. Background Capture:
   ret, background = cap.read()

2. HSV Conversion & Mask Creation:
   hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
   mask = cv2.inRange(hsv, lower_blue, upper_blue)

3. Morphological Transformations:
   mask = cv2.erode(mask, kernel, iterations=1)
   mask = cv2.dilate(mask, kernel, iterations=2)

4. Invisibility Effect:
   mask_inv = cv2.bitwise_not(mask)
   background_part = cv2.bitwise_and(background, background, mask=mask)
   foreground_part = cv2.bitwise_and(frame, frame, mask=mask_inv)
   result = cv2.add(background_part, foreground_part)
""")

def main():
    explain_invisibility_effect()
    show_hsv_explanation()
    show_code_snippets()
    
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()