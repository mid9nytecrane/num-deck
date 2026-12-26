import ctypes
import keyboard

# Read the starting state once (0x90 = Num Lock, lowest bit = on/off)
num_on = bool(ctypes.windll.user32.GetKeyState(0x90) & 1)

if num_on:
    print("Num Lock is ON. Press numpad keys (Esc to quit)")
else:
    print("Num Lock is OFF. Press Num Lock first (Esc to quit)")

while True:
    event = keyboard.read_event()  # waits for a key press or release

    if event.name == "esc":
        break

    if event.name == "num lock":
        # Flip on release, so holding the key down counts only once
        if event.event_type == keyboard.KEY_UP:
            num_on = not num_on
            print("Num Lock is ON" if num_on else "Num Lock is OFF")
        continue  # allowed here because we're inside a loop

    # React only to numpad keys being pressed down
    if event.event_type == keyboard.KEY_DOWN and event.is_keypad:
        if num_on:
            print(f"You pressed numpad {event.name}")
        else:
            print("Press Num Lock first")