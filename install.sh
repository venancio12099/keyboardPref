#!/bin/bash

echo "Installing Keyboard Preference script..."

# Create autostart directory if it doesn't exist
mkdir -p ~/.config/autostart

# Copy .desktop file
cp keyboardPref.desktop ~/.config/autostart/

# Make sure the .desktop file is executable
chmod +x ~/.config/autostart/keyboardPref.desktop

echo "All good! KeyboardPref will run automatically on next login."
