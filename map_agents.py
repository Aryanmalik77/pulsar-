import os
import re

agents_dir = 'pulsar_swarm/agents'
files = [f for f in os.listdir(agents_dir) if f.endswith('.py') and not f.startswith('__')]

for f in files:
    path = os.path.join(agents_dir, f)
    with open(path, 'r') as file:
        content = file.read()
        match = re.search(r'class (\w+)\(BasePulsarAgent\):', content)
        if match:
            print(f"{f}: {match.group(1)}")
        else:
            # Fallback for classes that might not explicitly inherit in the same line
            match = re.search(r'class (\w+)', content)
            if match:
                print(f"{f}: {match.group(1)} (Non-standard inherit)")
