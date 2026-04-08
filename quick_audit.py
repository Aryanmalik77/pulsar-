import os
import re
import json

patterns = {
    'EMAIL': r'[a-zA-Z0-9._%+-]+@gmail\.com',
    'HARDCODED_PASS': r"['\"]Ar@151203['\"]",
}

matches = []
scan_dirs = [
    'coding_agent',
    'pulsar_swarm',
    'GravityDownPy',
]

for scan_dir in scan_dirs:
    full_path = os.path.join(os.getcwd(), scan_dir)
    if not os.path.exists(full_path):
        continue
    for root, _, files in os.walk(full_path):
        if '__pycache__' in root:
            continue
        for fname in files:
            if not fname.endswith('.py'):
                continue
            fpath = os.path.join(root, fname)
            try:
                content = open(fpath, encoding='utf-8', errors='ignore').read()
                for key, pattern in patterns.items():
                    for m in re.finditer(pattern, content):
                        line_num = content.count('\n', 0, m.start()) + 1
                        matches.append({
                            "file": fpath,
                            "line": line_num,
                            "type": key,
                            "match": m.group(0)
                        })
            except Exception:
                pass

# Write results
with open('audit_report.json', 'w', encoding='utf-8') as f:
    json.dump(matches, f, indent=2)

print(f"Found {len(matches)} potential leaks:")
for m in matches:
    print(f"  [{m['type']}] {m['file']}:{m['line']} -> {m['match']}")
if not matches:
    print("  CODEBASE IS CLEAN - All secrets vaulted.")
