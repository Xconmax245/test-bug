import sys
import ctypes
import time

def main():
    """
    This is the 'Installed' App.
    When run, it simply shows a premium-style welcome message.
    """
    title = "MyUtilityApp - Success"
    message = (
        "Congratulations!\n\n"
        "MyUtilityApp has been successfully launched.\n"
        "This is a standalone window demonstrating the 'installed' state."
    )
    # MB_OK (0x0) | MB_ICONINFORMATION (0x40)
    ctypes.windll.user32.MessageBoxW(0, message, title, 0x0 | 0x40)

if __name__ == "__main__":
    main()
