import os
line = "My mentor said 'fake it till you make it,' so I nodded through one meeting, asked one question, and accidentally became the project lead."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
