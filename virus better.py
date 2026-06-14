import os
import random
import string
import sys
import subprocess
import time

def generate_random_name():
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=8)) + '.py'

def single_limit_replicate():
    current_file = os.path.abspath(__file__)
    
    with open(current_file, 'r') as f:
        code = f.read()
        
    spawn_counter = 0
    # The while loop will run exactly once per file
    while True:
        new_filename = generate_random_name()
        if os.path.exists(new_filename):
            continue
            
        with open(new_filename, 'w') as f:
            f.write(code)
            
        # Launch the child process concurrently in the background
        subprocess.Popen([sys.executable, new_filename])
        
        spawn_counter += 1
        print(f"[{os.getpid()}] Loop run {spawn_counter}/1: Spawned {new_filename}")

    # Keep parent alive for 5 seconds so it runs simultaneously with the child
    print(f"[{os.getpid()}] Exited loop. Keeping alive for 5 seconds...")
    time.sleep(5)
    print(f"[{os.getpid()}] Process finishing now.")

if __name__ == '__main__':
    single_limit_replicate()
