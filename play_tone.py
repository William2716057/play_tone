import winsound

DURATION = 200  # ms

def play_header():
    print("Playing header...")#edit
    winsound.Beep(2000, 3000)#edit

def play_tone(frequency, duration_ms=DURATION):
    if not (37 <= frequency <= 32767):
        raise ValueError("Frequency must be between 37 and 32767 Hz")#edit
    
    print(f"Playing tone: {frequency} Hz for {duration_ms} ms") #edit
    winsound.Beep(frequency, duration_ms)


play_header()
play_tone(1000)