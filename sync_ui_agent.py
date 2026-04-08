import os
import shutil
import re

SOURCE_DIR = r"C:\Users\HP\coding agent final - Copy\coding_agent\ui_agent"
TARGET_DIR = r"C:\Users\HP\Pulsar\pulsar_swarm\ui_interaction"

# Files to skip (to preserve local config/keys)
SKIP_FILES = [
    r"utils\config.py",
    r"utils/__init__.py",
]

def refactor_content(content):
    # Mapping old namespaces to new ones
    replacements = [
        (r'from coding_agent\.ui_agent', 'from pulsar_swarm.ui_interaction'),
        (r'from coding_agent', 'from pulsar_swarm.ui_interaction'),
        (r'coding_agent\.ui_agent', 'pulsar_swarm.ui_interaction'),
        (r'coding_agent\.', 'pulsar_swarm.ui_interaction.'),
    ]
    
    for old, new in replacements:
        content = re.sub(old, new, content)
    
    return content

def sync():
    print(f"Starting sync from {SOURCE_DIR} to {TARGET_DIR}...")
    
    for root, dirs, files in os.walk(SOURCE_DIR):
        # Calculate relative path from source
        rel_path = os.path.relpath(root, SOURCE_DIR)
        
        # Target directory to mirror
        dest_dir = os.path.join(TARGET_DIR, rel_path)
        os.makedirs(dest_dir, exist_ok=True)
        
        for file in files:
            rel_file_path = os.path.join(rel_path, file)
            src_file = os.path.join(root, file)
            dest_file = os.path.join(dest_dir, file)
            
            # Check if we should skip
            if any(rel_file_path == skip or rel_file_path.replace('/', '\\') == skip for skip in SKIP_FILES):
                print(f"Skipping: {rel_file_path}")
                continue
            
            if file.endswith('.py'):
                print(f"Syncing & Refactoring: {rel_file_path}")
                with open(src_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                new_content = refactor_content(content)
                
                with open(dest_file, 'w', encoding='utf-8') as f:
                    f.write(new_content)
            else:
                # Just copy non-py files (images, json, etc)
                print(f"Copying: {rel_file_path}")
                shutil.copy2(src_file, dest_file)

    print("Sync complete!")

if __name__ == "__main__":
    sync()
