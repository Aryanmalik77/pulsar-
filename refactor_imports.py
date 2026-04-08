import os
import re

def refactor_directory(target_dir):
    pattern = re.compile(r'coding_agent\.ui_agent')
    replacement = 'pulsar_swarm.ui_interaction'
    
    for root, dirs, files in os.walk(target_dir):
        for file in files:
            if file.endswith('.py'):
                file_path = os.path.join(root, file)
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                if pattern.search(content):
                    print(f"Refactoring: {file_path}")
                    new_content = pattern.sub(replacement, content)
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(new_content)

if __name__ == "__main__":
    target = r"C:\Users\HP\Pulsar\pulsar_swarm\ui_interaction"
    refactor_directory(target)
    print("Refactoring complete.")
