#To check if meme works fine and are accessible.

import os
from cases import MEMES

for name, info in MEMES.items():
    path = os.path.join("memes", info["image"])
    print(name, "OK" if os.path.exists(path) else "MISSING")