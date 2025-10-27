"""
Test script to verify that all required packages are installed correctly
"""

def test_imports():
    """Test importing all required packages"""
    try:
        import cv2
        print("✓ OpenCV imported successfully")
    except ImportError as e:
        print("✗ Failed to import OpenCV:", e)
        return False
    
    try:
        import numpy as np
        print("✓ NumPy imported successfully")
    except ImportError as e:
        print("✗ Failed to import NumPy:", e)
        return False
    
    try:
        import tkinter as tk
        print("✓ tkinter imported successfully")
    except ImportError as e:
        print("✗ Failed to import tkinter:", e)
        return False
    
    return True

def test_opencv_functionality():
    """Test basic OpenCV functionality"""
    try:
        import cv2
        import numpy as np
        
        # Create a simple test image
        test_img = np.zeros((100, 100, 3), dtype=np.uint8)
        test_img[:, :] = [255, 0, 0]  # Blue image
        
        # Test color conversion
        hsv_img = cv2.cvtColor(test_img, cv2.COLOR_BGR2HSV)
        print("✓ OpenCV color conversion working")
        
        # Test mask creation
        lower_blue = np.array([94, 80, 2])
        upper_blue = np.array([126, 255, 255])
        mask = cv2.inRange(hsv_img, lower_blue, upper_blue)
        print("✓ OpenCV mask creation working")
        
        return True
    except Exception as e:
        print("✗ OpenCV functionality test failed:", e)
        return False

def main():
    """Run all tests"""
    print("Testing InvisibleMe installation...")
    print("=" * 40)
    
    # Test imports
    if not test_imports():
        print("\nImport tests failed. Please check your installation.")
        return
    
    print()
    
    # Test functionality
    if not test_opencv_functionality():
        print("\nFunctionality tests failed.")
        return
    
    print("\n" + "=" * 40)
    print("All tests passed! You're ready to run InvisibleMe.")

if __name__ == "__main__":
    main()