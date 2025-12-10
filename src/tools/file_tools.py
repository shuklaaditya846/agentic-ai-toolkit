import os
import json

def read_file_tree(directory):
    return {name: read_file_tree(os.path.join(directory, name)) if os.path.isdir(os.path.join(directory, name)) else None for name in os.listdir(directory)}

def create_file(file_path, content=""):
    with open(file_path, 'w') as file:
        file.write(content)

def read_file(file_path):
    with open(file_path, 'r') as file:
        return file.read()

def modify_file(file_path, new_content):
    with open(file_path, 'w') as file:
        file.write(new_content)