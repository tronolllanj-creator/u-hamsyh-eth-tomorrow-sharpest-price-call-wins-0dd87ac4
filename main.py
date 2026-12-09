"""Write the ETH price call for Dec 10, 2026 to /output/entry.txt."""
import os

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write("ETH sinks to $1,380 tomorrow: 14 straight days of spot ETF outflows, led by BlackRock's ETHA, show institutions still exiting. A daily close above $1,520 kills this call.\n")
