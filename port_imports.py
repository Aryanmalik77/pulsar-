import os
import glob

target_dir = r"C:\Users\HP\coding agent final\coding_agent\ui_agent"

def port_imports(directory):
    files = glob.glob(os.path.join(directory, "**", "*.py"), recursive=True)
    count = 0
    for fpath in files:
        with open(fpath, "r", encoding="utf-8") as f:
            content = f.read()
        
        if "nanobot.agent.ui" in content:
            new_content = content.replace("nanobot.agent.ui", "coding_agent.ui_agent")
            with open(fpath, "w", encoding="utf-8") as f:
                f.write(new_content)
            count += 1
            print(f"Patched: {fpath}")
            
    print(f"Total files patched: {count}")

if __name__ == "__main__":
    port_imports(target_dir)
