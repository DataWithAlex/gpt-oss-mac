from __future__ import annotations
from typing import List, Dict

# Simple central place to shape messages if you adopt a stricter "Harmony" format later.
def make_harmony_messages(system: str, user: str) -> List[Dict[str, str]]:
    return [
        {"role": "system", "content": system},
        {"role": "user", "content": user},
    ]
