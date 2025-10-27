import cv2

def test_camera():
    """Simple script to test if camera is accessible"""
    print("Testing camera access...")
    
    # Try to open the camera
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open camera")
        return
    
    print("Camera opened successfully!")
    print("Press 'q' to close the camera window")
    
    while True:
        ret, frame = cap.read()
        
        if not ret:
            print("Error: Can't receive frame")
            break
            
        # Display the frame
        cv2.imshow('Camera Test - Press q to quit', frame)
        
        # Press 'q' to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    # Release everything
    cap.release()
    cv2.destroyAllWindows()
    print("Camera test completed!")

if __name__ == "__main__":
    test_camera()