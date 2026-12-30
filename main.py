import os

sentence = "Sorry — I saw you standing there with your shopping bag, but my timetable said I was already four minutes late, so I pretended your stop was just a very convincing bus-shaped mirage."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(sentence + "\n")
print(sentence)
