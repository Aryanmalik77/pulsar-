import os
import re
import json

class SecurityAuditEngine:
    """
    PULSAR SWARM - Security Audit Engine (Self-Healing Layer)
    ---------------------------------------------------------
    Performs a regex scan of the codebase for leaked secrets.
    """
    SECRET_PATTERNS = {
        "EMAIL": r"[a-zA-Z0-9._%+-]+@gmail\.com", # Specific to user's provided pattern
        "PASSWORD_HINT": r"['\"]Ar@151203['\"]",
        "GENERIC_PASS": r"(password|secret|key)\s*=\s*['\"][^'\"]+['\"]"
    }

    def __init__(self, root_dir: str):
        self.root_dir = root_dir
        self.matches = []

    def run_audit(self):
        print(f"\n[SecurityAudit] Initiating Swarm-wide scan on: {self.root_dir}")
        for root, _, files in os.walk(self.root_dir):
            if any(p in root for p in [".git", "__pycache__", "venv", ".idea"]):
                continue
            for file in files:
                if file.endswith(".py"):
                    self._audit_file(os.path.join(root, file))
        
        print(f"[SecurityAudit] Audit Complete. Found {len(self.matches)} potential leaks.")
        return self.matches

    def _audit_file(self, file_path: str):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                for key, pattern in self.SECRET_PATTERNS.items():
                    finds = re.finditer(pattern, content)
                    for match in finds:
                        self.matches.append({
                            "file": file_path,
                            "line": content.count('\n', 0, match.start()) + 1,
                            "type": key,
                            "secret": match.group(0)
                        })
        except Exception as e:
            print(f"[SecurityAudit] Warning: Failed to read {file_path}: {e}")

if __name__ == "__main__":
    audit = SecurityAuditEngine(os.getcwd())
    results = audit.run_audit()
    if results:
        print("\n--- SECURITY VULNERABILITIES DETECTED ---")
        for r in results:
            print(f"[LEAK] {r['file']} (Line {r['line']}): {r['type']}")
    else:
        print("\n✅ Codebase is CLEAN. All secrets are vaulted.")
