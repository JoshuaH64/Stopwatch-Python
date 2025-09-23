
"""
Stopwatch Application
---------------------
This is a simple terminal-based stopwatch written in Python.

Features:
- Start, stop, and reset the stopwatch using keyboard input.
- Shows elapsed time in seconds with two decimal places.
- Option to quit the application.

Usage Tips:
- Press Enter to start timing.
- Press Enter again to stop and see the elapsed time.
- After stopping, press Enter to reset and start again, or type 'q' and press Enter to quit.
- You can run this script in any terminal that supports Python.

Extra Tip: You can modify this script to show minutes/seconds, or to keep a history of times.
"""

import time

def stopwatch():
    print("\n==============================")
    print("      Simple Stopwatch")
    print("==============================")
    print("Press Enter to start, Enter to stop, and Enter again to reset.")
    print("Type 'q' and press Enter to quit.")
    print("------------------------------")
    while True:
        input("\nPress Enter to start timing...")
        start_time = time.time()
        input("Press Enter to stop timing...")
        end_time = time.time()
        elapsed = end_time - start_time
        print(f"Elapsed time: {elapsed:.2f} seconds")
        print("------------------------------")
        again = input("Press Enter to reset or type 'q' to quit: ")
        if again.lower() == 'q':
            print("Goodbye! Thanks for using the stopwatch.")
            break

if __name__ == "__main__":
    stopwatch()
    