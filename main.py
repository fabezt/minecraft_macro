import time 
import pyautogui 

# Basic infos
# Minecraft tempo 1 sec ≈ 4 Blocks
# Our project is 41 Blocks long and 5 wide
# So around 10 seconds per line and around 1.5 seconds per switch from lines

def main_macro():
    time.sleep(5)  # Wait for 5 seconds before starting the macro (Time to switch to Minecraft window)
    pyautogui.mouseDown()  # Hold down the left mouse button
    pyautogui.keyDown("d")
    time.sleep(10)  # Hold the "d" key for 10 seconds
    pyautogui.keyUp("d") # Release the "d" key
    pyautogui.keyDown("w")
    time.sleep(1.5)  # Hold the "w" key for 1.5 seconds
    pyautogui.keyUp("w") # Release the "w" key
    pyautogui.keyDown("a")
    time.sleep(10)  # Hold the "a" key for 10 seconds
    pyautogui.keyUp("a") # Release the "a" key
    pyautogui.keyDown("w")
    time.sleep(1.5)  # Hold the "w" key for 1.5 seconds
    pyautogui.keyUp("w") # Release the "w" key

if __name__ == "__main__":
    for i in range(5):  # Repeat the macro 5 times
        main_macro()    