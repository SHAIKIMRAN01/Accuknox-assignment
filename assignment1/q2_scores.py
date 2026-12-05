import json
import urllib.request
import matplotlib.pyplot as plt

# api url (run "python -m http.server 8000" in this folder first)
url = "http://localhost:8000/scores.json"

try:
    r = urllib.request.urlopen(url, timeout=5)
    a = json.loads(r.read())
    print("data fetched from api")
except Exception:
    print("server not running, reading scores.json file")
    with open("scores.json") as f:
        a = json.load(f)

# average of all scores
total = 0
for x in a:
    total = total + x["score"]
avg = total / len(a)
print("total records:", len(a))
print("average score:", round(avg, 2))

# average for each student
b = {}
for x in a:
    n = x["name"]
    if n not in b:
        b[n] = []
    b[n].append(x["score"])

c = {}
for n in b:
    c[n] = sum(b[n]) / len(b[n])
    print(n, "->", c[n])

# bar chart
names = list(c.keys())
vals = list(c.values())

plt.figure(figsize=(8, 5))
plt.bar(names, vals, color="skyblue")
plt.axhline(avg, color="red", linestyle="--", label="class avg = " + str(round(avg, 2)))
plt.title("Avarage Score of Students")
plt.xlabel("Students")
plt.ylabel("Score")
plt.ylim(0, 100)
plt.legend()
plt.savefig("scores_chart.png")
plt.show()
