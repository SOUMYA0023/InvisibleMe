import cv2
import numpy as np
import time

class InvisibilityCloak:
    def __init__(self):
        # Initialize camera
        self.cap = cv2.VideoCapture(0)
        
        # Color range for blue cloth in HSV (can be adjusted)
        self.lower_blue = np.array([94, 80, 2])
        self.upper_blue = np.array([126, 255, 255])
        
        # Background frame storage
        self.background = None
        
        # Morphological transformation kernels
        self.kernel_erode = np.ones((3, 3), np.uint8)
        self.kernel_dilate = np.ones((5, 5), np.uint8)
        
        # Countdown timer for background capture
        self.countdown_time = 3
    
    def capture_background(self):
        """Capture and store the background frame"""
        print(f"Capturing background in {self.countdown_time} seconds...")
        print("Please move away from the camera!")
        
        # Countdown before capturing background
        for i in range(self.countdown_time, 0, -1):
            ret, frame = self.cap.read()
            if not ret:
                continue
                
            # Display countdown on frame
            countdown_frame = frame.copy()
            cv2.putText(countdown_frame, f"Background capture in: {i}", 
                       (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            cv2.imshow('Setup', countdown_frame)
            cv2.waitKey(1000)
        
        # Capture the background
        ret, self.background = self.cap.read()
        if ret:
            print("Background captured successfully!")
            cv2.destroyWindow('Setup')
        else:
            print("Failed to capture background!")
    
    def create_mask(self, frame):
        """Create mask for blue color detection"""
        # Convert frame to HSV color space
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Create mask for blue color
        mask = cv2.inRange(hsv, self.lower_blue, self.upper_blue)
        
        # Apply morphological transformations to clean up the mask
        # Erosion to remove small white noise
        mask = cv2.erode(mask, self.kernel_erode, iterations=1)
        
        # Dilation to restore the size of the object
        mask = cv2.dilate(mask, self.kernel_dilate, iterations=2)
        
        # Additional smoothing
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, self.kernel_dilate)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, self.kernel_erode)
        
        return mask
    
    def apply_invisibility_effect(self, frame, mask):
        """Apply invisibility effect by replacing masked area with background"""
        # Invert the mask to get the non-blue areas
        mask_inv = cv2.bitwise_not(mask)
        
        # Extract the background where the blue cloth is present
        background_part = cv2.bitwise_and(self.background, self.background, mask=mask)
        
        # Extract the foreground (person) where the blue cloth is not present
        foreground_part = cv2.bitwise_and(frame, frame, mask=mask_inv)
        
        # Combine background and foreground parts
        invisibility_effect = cv2.add(background_part, foreground_part)
        
        return invisibility_effect
    
    def run(self):
        """Main loop to run the invisibility effect"""
        print("Starting invisibility cloak...")
        print("Press 'q' to quit")
        
        # Capture background first
        self.capture_background()
        
        # Check if background was captured
        if self.background is None:
            print("No background captured. Exiting.")
            return
        
        while True:
            # Read frame from camera
            ret, frame = self.cap.read()
            if not ret:
                print("Failed to read frame from camera")
                break
            
            # Create mask for blue color
            mask = self.create_mask(frame)
            
            # Apply invisibility effect
            result = self.apply_invisibility_effect(frame, mask)
            
            # Display the result
            cv2.imshow('Invisible Me', result)
            cv2.imshow('Original', frame)
            cv2.imshow('Mask', mask)
            
            # Exit on 'q' key press
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    
    def cleanup(self):
        """Release resources"""
        self.cap.release()
        cv2.destroyAllWindows()

def main():
    # Create invisibility cloak instance
    cloak = InvisibilityCloak()
    
    try:
        # Run the invisibility effect
        cloak.run()
    except KeyboardInterrupt:
        print("\\nInterrupted by user")
    finally:
        # Clean up resources
        cloak.cleanup()

if __name__ == "__main__":
    main()