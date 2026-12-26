import keyboard
import ctypes
import subprocess
import os

# ========================================================================
#  num deck project
#=========================================================================

def main():
    #launch apps
    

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
                if event.name == "1":
                    subprocess.Popen([r"C:\Windows\System32\notepad.exe"])
                elif event.name == "2":
                    subprocess.Popen([r"C:\Program Files\Google\Chrome\Application\chrome.exe"])
                elif event.name == "3":
                    subprocess.Popen([r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"])
                elif event.name == "4":
                    os.startfile("whatsapp:")
                elif event.name == "5":
                    os.startfile("claude:")
                elif event.name == "6":
                    os.startfile("https://www.youtube.com:")
                elif event.name == "7":
                    os.startfile("vscode:")
                elif event.name == "8":
                    os.startfile(r"shell:AppsFolder\38833FF26BA1D.UnigramPreview_g9c9v27vpyspw!App")
                elif event.name == "9":
                    os.startfile("powershell.exe")
            else:
                print("press Num lock first.")


if __name__ == "__main__":
    main()