import time
import sys
from engine import AegisEngine

def main():
    game = AegisEngine()
    print("Aegis-Grid Initializing...")
    try:
        while True:
            # We use a simple non-blocking input check
            import msvcrt
            key = msvcrt.getch().decode('utf-8').lower() if msvcrt.kbhit() else None
            game.update(key)
            time.sleep(0.05)
    except KeyboardInterrupt:
        print("\nSystem Shutting Down. Saving State...")
        sys.exit()

if __name__ == "__main__":
    main()