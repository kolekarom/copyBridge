import time
import pyperclip
from pynput.keyboard import Controller, Key, GlobalHotKeys

keyboard = Controller()

def execute_typing_from_clipboard():
    text_to_type = pyperclip.paste()

    if not text_to_type:
        print("⚠️ Clipboard is empty. Nothing to type.")
        return

    print("✅ Hotkey detected! Text from clipboard is ready.")
    print("Typing will start in 3 seconds. Switch to your target window now!")
    time.sleep(2)

    print("⌨️ Typing started...")
    lines = text_to_type.splitlines()
    for line in lines:
        stripped_line = line.lstrip()
        for char in stripped_line:
            keyboard.type(char)
            time.sleep(0.01)

        # Press Escape to close popups
        keyboard.press(Key.esc)
        keyboard.release(Key.esc)
        # Press Enter for new line
        keyboard.press(Key.enter)
        keyboard.release(Key.enter)
        time.sleep(0.05)

    print("✅ Typing complete!")

def main():
    print("🚀 Script running on macOS with hotkey ⌘+⇧+Q.")
    print("Press Ctrl+C in terminal to stop.")
    
    with GlobalHotKeys({
        '<cmd>+<shift>+k': execute_typing_from_clipboard
    }) as h:
        h.join()

if __name__ == "__main__":
    main()
