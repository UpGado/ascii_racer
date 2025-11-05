import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from asciiracer.game import Game

if __name__ == "__main__":
    print("Testing ASCII Racer Game...")
    try:
        game = Game()
        print("Game initialized successfully!")
        print("Starting game loop...")
        game.run()
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()