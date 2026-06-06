import json

with open("../../.pingcode/society.json") as f:
    data = json.load(f)

agents = sorted(data["agents"], key=lambda a: a["name"])

cards = []
for a in agents:
    name = a["name"]
    aid = a["id"]
    life = a.get("life_memory", "")
    work = a.get("work_memory", "")
    energy = a.get("initial_energy", 0)
    card = open("card-template.html").read()
    card = card.replace("{{NAME}}", name)
    card = card.replace("{{ID}}", aid)
    card = card.replace("{{ENERGY}}", str(energy))
    card = card.replace("{{LIFE}}", life)
    card = card.replace("{{WORK}}", work)
    cards.append(card)

cards_html = "\n".join(cards)

template = open("page-template.html").read()
html = template.replace("{{CARDS}}", cards_html)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)
print("index.html generated OK")
