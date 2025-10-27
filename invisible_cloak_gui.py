import cv2
import numpy as np
import tkinter as tk
from tkinter import ttk
import threading
import time

class InvisibilityCloakGUI:
    def __init__(self):
        # Initialize camera
        self.cap = None
        
        # Background frame storage
        self.background = None
        
        # Morphological transformation kernels
        self.kernel_erode = np.ones((3, 3), np.uint8)
        self.kernel_dilate = np.ones((5, 5), np.uint8)
        
        # Countdown timer for background capture
        self.countdown_time = 3
        
        # Color range for cloth in HSV (initially blue)
        self.lower_hue = 94
        self.lower_saturation = 80
        self.lower_value = 2
        self.upper_hue = 126
        self.upper_saturation = 255
        self.upper_value = 255
        
        # Control variables
        self.is_running = False
        self.is_capturing = False
        
        # Create GUI
        self.create_gui()
    
    def create_gui(self):
        """Create the GUI with controls"""
        self.root = tk.Tk()
        self.root.title("InvisibleMe - Invisibility Cloak")
        self.root.geometry("500x700")
        
        # Title
        title_label = tk.Label(self.root, text="InvisibleMe", font=("Arial", 20, "bold"))
        title_label.pack(pady=10)
        
        # Color calibration frame
        color_frame = ttk.LabelFrame(self.root, text="Color Calibration", padding=(10, 5))
        color_frame.pack(padx=10, pady=5, fill="x")
        
        # Lower HSV values
        lower_frame = ttk.Frame(color_frame)
        lower_frame.pack(fill="x", pady=5)
        
        tk.Label(lower_frame, text="Lower HSV:").pack(side="left")
        
        self.lower_hue_slider = tk.Scale(lower_frame, from_=0, to=179, orient="horizontal", 
                                        label="Hue", command=self.update_lower_hue)
        self.lower_hue_slider.set(self.lower_hue)
        self.lower_hue_slider.pack(side="left", padx=5)
        
        self.lower_saturation_slider = tk.Scale(lower_frame, from_=0, to=255, orient="horizontal", 
                                               label="Saturation", command=self.update_lower_saturation)
        self.lower_saturation_slider.set(self.lower_saturation)
        self.lower_saturation_slider.pack(side="left", padx=5)
        
        self.lower_value_slider = tk.Scale(lower_frame, from_=0, to=255, orient="horizontal", 
                                          label="Value", command=self.update_lower_value)
        self.lower_value_slider.set(self.lower_value)
        self.lower_value_slider.pack(side="left", padx=5)
        
        # Upper HSV values
        upper_frame = ttk.Frame(color_frame)
        upper_frame.pack(fill="x", pady=5)
        
        tk.Label(upper_frame, text="Upper HSV:").pack(side="left")
        
        self.upper_hue_slider = tk.Scale(upper_frame, from_=0, to=179, orient="horizontal", 
                                        label="Hue", command=self.update_upper_hue)
        self.upper_hue_slider.set(self.upper_hue)
        self.upper_hue_slider.pack(side="left", padx=5)
        
        self.upper_saturation_slider = tk.Scale(upper_frame, from_=0, to=255, orient="horizontal", 
                                               label="Saturation", command=self.update_upper_saturation)
        self.upper_saturation_slider.set(self.upper_saturation)
        self.upper_saturation_slider.pack(side="left", padx=5)
        
        self.upper_value_slider = tk.Scale(upper_frame, from_=0, to=255, orient="horizontal", 
                                          label="Value", command=self.update_upper_value)
        self.upper_value_slider.set(self.upper_value)
        self.upper_value_slider.pack(side="left", padx=5)
        
        # Controls frame
        controls_frame = ttk.LabelFrame(self.root, text="Controls", padding=(10, 5))
        controls_frame.pack(padx=10, pady=5, fill="x")
        
        # Buttons
        buttons_frame = ttk.Frame(controls_frame)
        buttons_frame.pack(fill="x", pady=5)
        
        self.start_button = ttk.Button(buttons_frame, text="Start Camera", command=self.start_camera)
        self.start_button.pack(side="left", padx=5)
        
        self.stop_button = ttk.Button(buttons_frame, text="Stop Camera", command=self.stop_camera, state="disabled")
        self.stop_button.pack(side="left", padx=5)
        
        self.capture_button = ttk.Button(buttons_frame, text="Capture Background", command=self.capture_background_thread, state="disabled")
        self.capture_button.pack(side="left", padx=5)
        
        # Countdown selection
        countdown_frame = ttk.Frame(controls_frame)
        countdown_frame.pack(fill="x", pady=5)
        
        tk.Label(countdown_frame, text="Countdown (seconds):").pack(side="left")
        self.countdown_var = tk.StringVar(value=str(self.countdown_time))
        countdown_spinbox = ttk.Spinbox(countdown_frame, from_=1, to=10, width=5, textvariable=self.countdown_var)
        countdown_spinbox.pack(side="left", padx=5)
        
        # Status label
        self.status_label = tk.Label(self.root, text="Status: Ready", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_label.pack(side="bottom", fill="x")
        
        # Instructions
        instructions_frame = ttk.LabelFrame(self.root, text="Instructions", padding=(10, 5))
        instructions_frame.pack(padx=10, pady=5, fill="x")
        
        instructions = [
            "1. Adjust HSV sliders to match your cloth color",
            "2. Click 'Start Camera' to begin",
            "3. Click 'Capture Background' to save background",
            "4. Show your colored cloth to the camera",
            "5. Press 'q' or click 'Stop Camera' to exit"
        ]
        
        for instruction in instructions:
            tk.Label(instructions_frame, text=instruction, anchor="w").pack(anchor="w")
    
    def update_lower_hue(self, value):
        self.lower_hue = int(value)
    
    def update_lower_saturation(self, value):
        self.lower_saturation = int(value)
    
    def update_lower_value(self, value):
        self.lower_value = int(value)
    
    def update_upper_hue(self, value):
        self.upper_hue = int(value)
    
    def update_upper_saturation(self, value):
        self.upper_saturation = int(value)
    
    def update_upper_value(self, value):
        self.upper_value = int(value)
    
    def start_camera(self):
        """Start the camera feed"""
        if not self.is_running:
            self.cap = cv2.VideoCapture(0)
            if not self.cap.isOpened():
                self.status_label.config(text="Status: Error - Could not open camera")
                return
            
            self.is_running = True
            self.start_button.config(state="disabled")
            self.stop_button.config(state="normal")
            self.capture_button.config(state="normal")
            self.status_label.config(text="Status: Camera started")
            
            # Start video loop in separate thread
            self.video_thread = threading.Thread(target=self.video_loop)
            self.video_thread.daemon = True
            self.video_thread.start()
    
    def stop_camera(self):
        """Stop the camera feed"""
        self.is_running = False
        if self.cap:
            self.cap.release()
        
        # Close all OpenCV windows
        cv2.destroyAllWindows()
        
        self.start_button.config(state="normal")
        self.stop_button.config(state="disabled")
        self.capture_button.config(state="disabled")
        self.status_label.config(text="Status: Camera stopped")
    
    def capture_background_thread(self):
        """Start background capture in a separate thread"""
        if not self.is_capturing:
            self.is_capturing = True
            capture_thread = threading.Thread(target=self.capture_background)
            capture_thread.daemon = True
            capture_thread.start()
    
    def capture_background(self):
        """Capture and store the background frame"""
        if not self.cap:
            self.status_label.config(text="Status: Error - Camera not started")
            self.is_capturing = False
            return
        
        self.status_label.config(text=f"Status: Capturing background in {self.countdown_time} seconds...")
        
        # Update countdown time from GUI
        try:
            self.countdown_time = int(self.countdown_var.get())
        except ValueError:
            self.countdown_time = 3
        
        # Countdown before capturing background
        for i in range(self.countdown_time, 0, -1):
            if not self.is_running:
                self.is_capturing = False
                return
            
            self.status_label.config(text=f"Status: Move away! Capturing in {i}...")
            time.sleep(1)
        
        # Capture the background
        ret, self.background = self.cap.read()
        if ret:
            self.status_label.config(text="Status: Background captured successfully!")
        else:
            self.status_label.config(text="Status: Failed to capture background!")
        
        self.is_capturing = False
    
    def create_mask(self, frame):
        """Create mask for the selected color range"""
        # Get current HSV values from sliders
        lower_blue = np.array([self.lower_hue, self.lower_saturation, self.lower_value])
        upper_blue = np.array([self.upper_hue, self.upper_saturation, self.upper_value])
        
        # Convert frame to HSV color space
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Create mask for selected color range
        mask = cv2.inRange(hsv, lower_blue, upper_blue)
        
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
        # Check if background is captured
        if self.background is None:
            return frame
        
        # Ensure background matches frame size
        if self.background.shape[:2] != frame.shape[:2]:
            self.background = cv2.resize(self.background, (frame.shape[1], frame.shape[0]))
        
        # Invert the mask to get the non-colored areas
        mask_inv = cv2.bitwise_not(mask)
        
        # Extract the background where the cloth is present
        background_part = cv2.bitwise_and(self.background, self.background, mask=mask)
        
        # Extract the foreground (person) where the cloth is not present
        foreground_part = cv2.bitwise_and(frame, frame, mask=mask_inv)
        
        # Combine background and foreground parts
        invisibility_effect = cv2.add(background_part, foreground_part)
        
        return invisibility_effect
    
    def video_loop(self):
        """Main video processing loop"""
        while self.is_running:
            if not self.cap:
                break
            
            ret, frame = self.cap.read()
            if not ret:
                continue
            
            # Create mask for selected color
            mask = self.create_mask(frame)
            
            # Apply invisibility effect
            result = self.apply_invisibility_effect(frame, mask)
            
            # Display the result
            cv2.imshow('Invisible Me - Press q to exit', result)
            cv2.imshow('Original', frame)
            cv2.imshow('Mask', mask)
            
            # Exit on 'q' key press
            if cv2.waitKey(1) & 0xFF == ord('q'):
                self.root.after(0, self.stop_camera)
                break
    
    def run(self):
        """Run the GUI application"""
        self.root.mainloop()

def main():
    app = InvisibilityCloakGUI()
    app.run()

if __name__ == "__main__":
    main()