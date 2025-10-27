import cv2
import numpy as np

def create_sample_images():
    """
    Create sample images to demonstrate the invisibility effect
    """
    # Create a sample background (empty room)
    background = np.ones((400, 600, 3), dtype=np.uint8) * 255  # White background
    # Add some room features
    cv2.rectangle(background, (50, 300), (550, 350), (150, 150, 150), -1)  # Floor
    cv2.rectangle(background, (100, 150), (200, 250), (200, 200, 200), -1)  # Window
    cv2.rectangle(background, (400, 200), (500, 300), (180, 180, 220), -1)  # Door
    
    # Create a sample scene with a person (stick figure)
    scene_with_person = background.copy()
    # Draw a simple stick figure person
    cv2.circle(scene_with_person, (300, 100), 30, (0, 0, 0), -1)  # Head
    cv2.line(scene_with_person, (300, 130), (300, 250), (0, 0, 0), 3)  # Body
    cv2.line(scene_with_person, (300, 170), (250, 150), (0, 0, 0), 3)  # Left arm
    cv2.line(scene_with_person, (300, 170), (350, 150), (0, 0, 0), 3)  # Right arm
    cv2.line(scene_with_person, (300, 250), (270, 300), (0, 0, 0), 3)  # Left leg
    cv2.line(scene_with_person, (300, 250), (330, 300), (0, 0, 0), 3)  # Right leg
    
    # Add a blue cloak to the person
    # Create a blue polygon for the cloak
    cloak_points = np.array([[270, 130], [330, 130], [350, 220], [250, 220]], np.int32)
    cv2.fillPoly(scene_with_person, [cloak_points], (255, 0, 0))  # Blue cloak
    
    # Create the invisibility effect (replace blue cloak with background)
    invisibility_effect = scene_with_person.copy()
    # Create mask for blue color (simplified for demo)
    hsv = cv2.cvtColor(scene_with_person, cv2.COLOR_BGR2HSV)
    lower_blue = np.array([94, 80, 2])
    upper_blue = np.array([126, 255, 255])
    mask = cv2.inRange(hsv, lower_blue, upper_blue)
    
    # Apply invisibility effect
    mask_inv = cv2.bitwise_not(mask)
    background_part = cv2.bitwise_and(background, background, mask=mask)
    foreground_part = cv2.bitwise_and(scene_with_person, scene_with_person, mask=mask_inv)
    invisibility_effect = cv2.add(background_part, foreground_part)
    
    return background, scene_with_person, invisibility_effect, mask

def show_effect_demo():
    """
    Show a demonstration of the invisibility effect using sample images
    """
    print("Creating sample images to demonstrate the invisibility effect...")
    
    # Create sample images
    background, scene_with_person, invisibility_effect, mask = create_sample_images()
    
    # Display the images
    cv2.imshow('Background (Empty Room)', background)
    cv2.imshow('Scene with Person (Blue Cloak)', scene_with_person)
    cv2.imshow('Color Mask (Blue Areas)', mask)
    cv2.imshow('Invisibility Effect (Blue Cloak is Invisible)', invisibility_effect)
    
    print("Showing sample images demonstrating the invisibility effect:")
    print("1. Background (Empty Room) - What the camera sees without the person")
    print("2. Scene with Person (Blue Cloak) - Person wearing a blue cloak")
    print("3. Color Mask (Blue Areas) - Binary mask showing detected blue areas")
    print("4. Invisibility Effect (Blue Cloak is Invisible) - Final result")
    print("\nPress any key to close all windows...")
    
    # Wait for key press
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    print("Demo completed!")

def explain_effect():
    """
    Provide a text explanation of the invisibility effect
    """
    explanation = """
INVISIBILITY EFFECT DEMONSTRATION
=================================

This demo shows how the invisibility effect works using sample images:

1. BACKGROUND IMAGE:
   - Represents what the camera sees when no person is present
   - Captured at the start of the program

2. SCENE WITH PERSON:
   - Shows a person wearing a blue cloak
   - This is what the camera sees during normal operation

3. COLOR MASK:
   - Binary image showing where blue color is detected
   - White areas = detected blue pixels
   - Black areas = everything else

4. INVISIBILITY EFFECT:
   - Final result showing the invisibility effect
   - Blue cloak area is replaced with background
   - Person's head and body (non-blue) remain visible

HOW THE ALGORITHM WORKS:
-----------------------
1. Capture background image when no person is present
2. For each new frame:
   a. Convert to HSV color space
   b. Create mask for blue color range
   c. Apply morphological operations to clean mask
   d. Replace masked areas with background pixels
   e. Keep non-masked areas from current frame
3. Display the combined result

This creates the illusion that the blue cloak is invisible!
"""
    print(explanation)

def main():
    explain_effect()
    show_effect_demo()

if __name__ == "__main__":
    main()