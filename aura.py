import json
import os
import subprocess
import re

AI_NAME = "Aura"

# This looks for a tiny file called 'memory.json' to remember you
def get_name():
    if os.path.exists('memory.json'):
        with open('memory.json', 'r') as f:
            return json.load(f).get('name', 'Bossman')
    return 'Bossman'

def speak(text):
    # 1. Clean the text: Specifically target any 'dk' or '0B' progress strings
    clean_text = re.sub(r'\b\d+(dk|B|KB|MB|GB)\b', '', text)
    clean_text = re.sub(r'⠋|⠙|⠹|⠸|⠼|⠴|⠦|⠧|⠇|⠏', '', clean_text) # Removes the 'spinner' icons
    clean_text = clean_text.strip()

    if not clean_text: return

    # 2. Kill current speech instantly
    subprocess.run(['pkill', 'termux-tts-speak'], stderr=subprocess.DEVNULL)

    # 3. Speak the clean text
    subprocess.Popen(['termux-tts-speak', '-l', 'en-GB', '-v', '2', '-p', '1.0', '-r', '1.0', clean_text])

def get_ai_response(user_input):
    user_name = get_name()
    # ALL instructions must be inside these triple quotes
    prompt = (f"Instruction: You are {AI_NAME}, a sophisticated British assistant. "
              f"You are talking to {user_name}. Only address them as {user_name} when natural. "
              f"Speak in plain, clear, modern English. No slang, no 'ye', or 'lad'. "
              f"User said: {user_input}")

    try:
        # Running Ollama to get the response
        result = subprocess.run(['ollama', 'run', 'llama3.2:1b', prompt],
                                capture_output=True, text=True, timeout=60)
        return result.stdout.strip()
    except Exception as e:
        return "I'm sorry, I'm having trouble thinking right now."

def main():
    print(f"--- {AI_NAME} Clean Logic ---")
    speak("Aura is online. I am speaking clearly now.")

    while True:
        mode = input("\n[V]oice | [T]ype | [S]top | [Q]uit: ").lower()

        if mode == 's':
            subprocess.run(['pkill', 'termux-tts-speak'])
            continue
        elif mode == 'q':
            subprocess.run(['pkill', 'termux-tts-speak'])
            break
        elif mode == 'v':
            try:
                user_input = subprocess.check_output(["termux-speech-to-text"], text=True).strip()
                if not user_input: continue
                print(f"You: {user_input}")
            except:
                print("Microphone error."); continue
        else:
            user_input = input("Message: ")

        response = get_ai_response(user_input)
        print(f"{AI_NAME}: {response}")
        speak(response)

if __name__ == "__main__":
    main()
  
