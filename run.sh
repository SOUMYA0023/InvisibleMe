#!/bin/bash

# InvisibleMe - Run Script

echo "==================================="
echo "    InvisibleMe - Invisibility Cloak"
echo "==================================="

echo "Choose an option:"
echo "1. Run basic version (invisible_cloak.py)"
echo "2. Run GUI version (invisible_cloak_gui.py)"
echo "3. Install dependencies"
echo "4. Test installation"
echo "5. Exit"
echo "==================================="

read -p "Enter your choice (1-5): " choice

case $choice in
    1)
        echo "Running basic version..."
        python3 invisible_cloak.py
        ;;
    2)
        echo "Running GUI version..."
        python3 invisible_cloak_gui.py
        ;;
    3)
        echo "Installing dependencies..."
        pip3 install -r requirements.txt
        ;;
    4)
        echo "Testing installation..."
        python3 test_installation.py
        ;;
    5)
        echo "Exiting..."
        exit 0
        ;;
    *)
        echo "Invalid choice. Please run the script again and select a valid option."
        exit 1
        ;;
esac