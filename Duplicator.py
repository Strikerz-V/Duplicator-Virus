import os
import random
import string
import sys
import time
import subprocess

def generate_random_name(length=10):
    """Generates a random 10-character filename."""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length)) + ".py"

def show_warning():
    """Displays a security warning and requires user consent."""
    os.system('clear')  # Clears the Termux screen
    print("="*45)
    print("      ⚠️  CYBERSECURITY SIMULATION  ⚠️      ")
    print("="*45)
    print("WARNING: This script will begin self-replication.")
    print("1. It will create new files in this folder.")
    print("2. It may consume storage and CPU resources.")
    print("3. An alert sound will play in the background.")
    print("4. Use CTRL+C in Termux to FORCE STOP.")
    print("-" * 45)
    
    agreement = input("Type 'I AGREE' to start the simulation: ")
    return agreement.upper() == "I AGREE"

def play_sound():
    """Plays the duplicator sound in the background repeatedly."""
    try:
        subprocess.Popen(["play", "-q", "Duplicator_Sound.wav", "repeat", "-"], 
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except:
        print("[!] Note: Install 'sox' to hear the alert sound (pkg install sox)")

def start_replication():
    if "Duplicator.py" in sys.argv[0]:
        if not show_warning():
            print("\n[!] Simulation Aborted by User.")
            return
        play_sound()

    new_filename = generate_random_name()
    current_file = sys.argv[0]

    with open(current_file, 'r') as f:
        code = f.read()

    unique_signature = f"\n# Unique_ID: {generate_random_name(12)}"
    
    try:
        with open(new_filename, 'w') as f:
            f.write(code + unique_signature)
        
        print(f"[+] Clone Created: {new_filename}")
        
        time.sleep(0)
        
        os.system(f"python {new_filename}")

    except Exception as e:
        print(f"[!] Error: {e}")

if __name__ == "__main__":
    start_replication()
