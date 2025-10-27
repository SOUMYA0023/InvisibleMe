import cv2
import numpy as np

def create_gui_preview():
    """
    Create a preview image showing what the GUI would look like
    """
    # Create a blank image
    height, width = 600, 800
    img = np.ones((height, width, 3), dtype=np.uint8) * 240  # Light gray background
    
    # Add title
    cv2.putText(img, "InvisibleMe - Invisibility Cloak", (width//2-200, 40), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    
    # Draw color calibration section
    cv2.rectangle(img, (50, 70), (width-50, 200), (200, 200, 200), -1)
    cv2.rectangle(img, (50, 70), (width-50, 200), (100, 100, 100), 2)
    cv2.putText(img, "Color Calibration", (70, 90), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
    
    # Draw slider representations
    # Lower HSV sliders
    cv2.putText(img, "Lower HSV:", (70, 120), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
    
    # Hue slider
    cv2.rectangle(img, (180, 110), (330, 130), (180, 180, 180), -1)
    cv2.rectangle(img, (180, 110), (330, 130), (100, 100, 100), 1)
    cv2.rectangle(img, (240, 110), (260, 130), (0, 100, 200), -1)  # Slider handle
    cv2.putText(img, "H: 94", (340, 125), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
    
    # Saturation slider
    cv2.rectangle(img, (180, 140), (330, 160), (180, 180, 180), -1)
    cv2.rectangle(img, (180, 140), (330, 160), (100, 100, 100), 1)
    cv2.rectangle(img, (260, 140), (280, 160), (0, 100, 200), -1)  # Slider handle
    cv2.putText(img, "S: 80", (340, 155), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
    
    # Value slider
    cv2.rectangle(img, (180, 170), (330, 190), (180, 180, 180), -1)
    cv2.rectangle(img, (180, 170), (330, 190), (100, 100, 100), 1)
    cv2.rectangle(img, (200, 170), (220, 190), (0, 100, 200), -1)  # Slider handle
    cv2.putText(img, "V: 2", (340, 185), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
    
    # Upper HSV sliders
    cv2.putText(img, "Upper HSV:", (70, 230), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
    
    # Hue slider
    cv2.rectangle(img, (180, 220), (330, 240), (180, 180, 180), -1)
    cv2.rectangle(img, (180, 220), (330, 240), (100, 100, 100), 1)
    cv2.rectangle(img, (270, 220), (290, 240), (0, 100, 200), -1)  # Slider handle
    cv2.putText(img, "H: 126", (340, 235), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
    
    # Saturation slider
    cv2.rectangle(img, (180, 250), (330, 270), (180, 180, 180), -1)
    cv2.rectangle(img, (180, 250), (330, 270), (100, 100, 100), 1)
    cv2.rectangle(img, (300, 250), (320, 270), (0, 100, 200), -1)  # Slider handle
    cv2.putText(img, "S: 255", (340, 265), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
    
    # Value slider
    cv2.rectangle(img, (180, 280), (330, 300), (180, 180, 180), -1)
    cv2.rectangle(img, (180, 280), (330, 300), (100, 100, 100), 1)
    cv2.rectangle(img, (300, 280), (320, 300), (0, 100, 200), -1)  # Slider handle
    cv2.putText(img, "V: 255", (340, 295), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
    
    # Draw controls section
    cv2.rectangle(img, (50, 320), (width-50, 420), (200, 200, 200), -1)
    cv2.rectangle(img, (50, 320), (width-50, 420), (100, 100, 100), 2)
    cv2.putText(img, "Controls", (70, 340), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
    
    # Draw buttons
    # Start button
    cv2.rectangle(img, (80, 360), (220, 400), (0, 200, 0), -1)
    cv2.rectangle(img, (80, 360), (220, 400), (0, 100, 0), 2)
    cv2.putText(img, "Start Camera", (100, 385), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    
    # Stop button
    cv2.rectangle(img, (250, 360), (390, 400), (200, 0, 0), -1)
    cv2.rectangle(img, (250, 360), (390, 400), (100, 0, 0), 2)
    cv2.putText(img, "Stop Camera", (270, 385), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    
    # Capture button
    cv2.rectangle(img, (420, 360), (620, 400), (255, 165, 0), -1)
    cv2.rectangle(img, (420, 360), (620, 400), (200, 120, 0), 2)
    cv2.putText(img, "Capture Background", (430, 385), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    
    # Countdown selector
    cv2.putText(img, "Countdown (seconds):", (80, 450), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
    cv2.rectangle(img, (280, 435), (330, 465), (255, 255, 255), -1)
    cv2.rectangle(img, (280, 435), (330, 465), (100, 100, 100), 1)
    cv2.putText(img, "3", (300, 455), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
    
    # Instructions section
    cv2.rectangle(img, (50, 480), (width-50, height-20), (200, 200, 200), -1)
    cv2.rectangle(img, (50, 480), (width-50, height-20), (100, 100, 100), 2)
    cv2.putText(img, "Instructions", (70, 500), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
    
    instructions = [
        "1. Adjust HSV sliders to match your cloth color",
        "2. Click 'Start Camera' to begin",
        "3. Click 'Capture Background' to save background",
        "4. Show your colored cloth to the camera",
        "5. Press 'q' or click 'Stop Camera' to exit"
    ]
    
    for i, instruction in enumerate(instructions):
        cv2.putText(img, instruction, (70, 525 + i*25), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
    
    return img

def main():
    # Create GUI preview
    gui_preview = create_gui_preview()
    
    # Display the preview
    cv2.imshow('InvisibleMe GUI Preview', gui_preview)
    print("Showing GUI preview of InvisibleMe application")
    print("Close the window or press any key to exit")
    
    # Wait for key press
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()