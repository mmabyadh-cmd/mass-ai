from brain import MASSBrain
from voice import speak
from memory import Memory

def main():
    print("="*60)
    print("I am MASS, M2A's Autonomous Support System, built by M2A.")
    print("Type 'help' | 'menu' | 'exit'")
    print("="*60)
    mem = Memory()
    brain = MASSBrain(mem)
    speak("Hello, I am MASS, ready.")
    while True:
        try:
            cmd = input("\nM2A > ").strip()
        except KeyboardInterrupt:
            break
        if not cmd:
            continue
        if cmd.lower() in ["exit","quit","bye"]:
            speak("Goodbye M2A")
            break
        if cmd.lower() in ["help","menu"]:
            print(brain.help_text())
            continue
        out = brain.handle(cmd)
        print(f"\nMASS > {out}")

if __name__ == "__main__":
    main()
