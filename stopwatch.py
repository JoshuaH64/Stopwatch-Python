import time

def stopwatch():
    print("Simple Stopwatch")
    print("Press Enter to start, Enter to stop, and Enter again to reset. Type 'q' and press Enter to quit.")
    while True:
        input("Press Enter to start")
        start_time = time.time()
        input("Press Enter to stop")
        end_time = time.time()
        elapsed = end_time - start_time
        print(f"Elapsed time: {elapsed:.2f} seconds")
        again = input("Press Enter to reset or type 'q' to quit: ")
        if again.lower() == 'q':
            print("Goodbye!")
            break

if __name__ == "__main__":
    stopwatch()