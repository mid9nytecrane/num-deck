import keyboard
import ctypes

# ========================================================================
#  num deck project
#=========================================================================

def main():
    # Read the starting state once (0x90 = Num Lock, lowest bit = on/off)
    num_on = bool(ctypes.windll.user32.GetKeyState(0x90) & 1)
    if num_on:
        print("Num lock is ON. Press numpad keys (esc to quit)")
    else:
        print("Num lick is OFF. Press num lock first (esc to quit)")


    while True:
        event = keyboard.read_event() # waits for a key press or release

        if event.name == 'esc':
            print("goodbye")
            break 

        if event.name == 'num lock':
            # Flip on release, so holding the key down counts only once
            if event.event_type == keyboard.KEY_UP:
                num_on = not num_on
                print("Num lock is ON" if num_on else "Num lock is OFF")
            continue 

        # React only to numpad keys being pressed down
        if event.event_type == keyboard.KEY_UP and event.is_keypad:
            if num_on:
                print(f"you pressed: {event.name}")
            else:
                print("press Num lock first.")


if __name__ == "__main__":
    main()