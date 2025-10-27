import cv2
import numpy as np
import time
import sys

class InvisibilityCloakDemo:
    def __init__(self):
        # Initialize camera
        self.cap = None
        self.camera_initialized = False
        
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
    
    def initialize_camera(self):
        """Initialize camera with error handling"""
        print("Initializing camera...")
        try:
            self.cap = cv2.VideoCapture(0)
            
            # Check if camera opened successfully
            if not self.cap.isOpened():
                print("Error: Could not open camera")
                print("Possible reasons:")
                print("1. Camera is being used by another application")
                print("2. Missing camera permissions")
                print("3. No camera hardware detected")
                return False
            
            # Try to read a frame to confirm camera is working
            ret, frame = self.cap.read()
            if not ret or frame is None:
                print("Error: Camera opened but cannot read frames")
                print("Try restarting your camera application or checking permissions")
                self.cap.release()
                return False
            
            # Set camera properties for better performance
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            
            self.camera_initialized = True
            print("Camera initialized successfully!")
            return True
            
        except Exception as e:
            print(f"Error initializing camera: {e}")
            return False
    
    def capture_background(self):
        """Capture and store the background frame"""
        if not self.camera_initialized:
            print("Camera not initialized!")
            return False
            
        print(f"Capturing background in {self.countdown_time} seconds...")
        print("Please move away from the camera!")
        
        # Countdown before capturing background
        for i in range(self.countdown_time, 0, -1):
            ret, frame = self.cap.read()
            if not ret or frame is None:
                print("Error reading frame during countdown")
                return False
                
            # Display countdown on frame
            countdown_frame = frame.copy()
            cv2.putText(countdown_frame, f"Background capture in: {i}", 
                       (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            cv2.imshow('Setup - Move Away!', countdown_frame)
            
            # Wait for 1 second or until user presses 'q'
            key = cv2.waitKey(1000) & 0xFF
            if key == ord('q'):
                cv2.destroyWindow('Setup - Move Away!')
                return False
        
        # Capture the background
        ret, frame = self.cap.read()
        if ret and frame is not None:
            self.background = frame.copy()
            print("Background captured successfully!")
            cv2.destroyWindow('Setup - Move Away!')
            return True
        else:
            print("Failed to capture background!")
            return False
    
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
        # Check if background was captured
        if self.background is None:
            return frame
        
        # Ensure background matches frame size
        if self.background.shape[:2] != frame.shape[:2]:
            self.background = cv2.resize(self.background, (frame.shape[1], frame.shape[0]))
        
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
        print("=" * 50)
        print("    InvisibleMe - Invisibility Cloak Demo")
        print("=" * 50)
        
        # Initialize camera
        if not self.initialize_camera():
            print("Cannot proceed without camera access. Exiting.")
            return
        
        print("Starting invisibility cloak...")
        print("Press 'q' to quit at any time")
        print()
        
        # Capture background first
        if not self.capture_background():
            print("Background capture failed or was cancelled.")
            self.cleanup()
            return
        
        # Check if background was captured
        if self.background is None:
            print("No background captured. Exiting.")
            self.cleanup()
            return
        
        print("Invisibility effect is now active!")
        print("Show your blue cloth to the camera to become invisible")
        print("Press 'q' to quit")
        
        frame_count = 0
        start_time = time.time()
        
        while True:
            # Read frame from camera
            ret, frame = self.cap.read()
            if not ret or frame is None:
                print("Error reading frame from camera")
                break
            
            # Create mask for blue color
            mask = self.create_mask(frame)
            
            # Apply invisibility effect
            result = self.apply_invisibility_effect(frame, mask)
            
            # Calculate FPS
            frame_count += 1
            elapsed_time = time.time() - start_time
            fps = frame_count / elapsed_time if elapsed_time > 0 else 0
            
            # Display FPS on result frame
            cv2.putText(result, f"FPS: {fps:.1f}", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            # Display the result
            cv2.imshow('Invisible Me - Press q to quit', result)
            cv2.imshow('Original', frame)
            cv2.imshow('Mask', mask)
            
            # Exit on 'q' key press
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    
    def cleanup(self):
        """Release resources"""
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()
        print("Resources cleaned up successfully!")

def show_demo_instructions():
    """Show instructions for the demo"""
    print("=" * 60)
    print("                 INVISIBLEME DEMO")
    print("=" * 60)
    print("HOW IT WORKS:")
    print("1. The program captures a background image")
    print("2. It detects blue colored objects in the video feed")
    print("3. It replaces the blue areas with the background")
    print("4. This creates an 'invisibility' effect for blue objects")
    print()
    print("INSTRUCTIONS:")
    print("1. Have a blue cloth or blue object ready")
    print("2. Move away from the camera during background capture")
    print("3. Return with the blue cloth in front of the camera")
    print("4. The blue area will become invisible!")
    print("5. Press 'q' to quit anytime")
    print()
    print("NOTE: Make sure this application has camera permissions")
    print("on your system for it to work properly.")
    print("=" * 60)
    print()

def main():
    # Show demo instructions
    show_demo_instructions()
    
    # Ask user to continue
    response = input("Press Enter to start the demo, or 'q' to quit: ")
    if response.lower() == 'q':
        print("Demo cancelled by user.")
        return
    
    # Create invisibility cloak instance
    cloak = InvisibilityCloakDemo()
    
    try:
        # Run the invisibility effect
        cloak.run()
    except KeyboardInterrupt:
        print("\nInterrupted by user")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
    finally:
        # Clean up resources
        cloak.cleanup()
        print("Thank you for trying InvisibleMe!")

if __name__ == "__main__":
    main()