import json
import sqlite3
import urllib.request

# book data from open library api
url = "https://openlibrary.org/search.json?q=python&limit=10&fields=title,author_name,first_publish_year"

# if api not working use this
sample = [
    {"title": "Fluent Python", "author_name": ["Luciano Ramalho"], "first_publish_year": 2015},
    {"title": "Python Crash Course", "author_name": ["Eric Matthes"], "first_publish_year": 2015},
    {"title": "Learning Python", "author_name": ["Mark Lutz"], "first_publish_year": 1999},
    {"title": "Think Python", "author_name": ["Allen B. Downey"], "first_publish_year": 2012},
]

try:
    r = urllib.request.urlopen(url, timeout=10)
    data = json.loads(r.read())
    a = data["docs"]
    print("data fetched from api")
except Exception as e:
    print("api error:", e)
    print("using sample data")
    a = sample

con = sqlite3.connect("books.db")
cur = con.cursor()

cur.execute("""create table if not exists books(
    id integer primary key autoincrement,
    title text not null,
    author text,
    year integer,
    unique(title, author))""")

# insert books
for b in a:
    t = b.get("title")
    if not t:
        continue
    au = ", ".join(b.get("author_name", ["Unknown"]))
    y = b.get("first_publish_year")
    cur.execute("insert or ignore into books(title, author, year) values(?,?,?)", (t, au, y))

con.commit()

# show data
cur.execute("select * from books order by year")
rows = cur.fetchall()
print()
print("ID  TITLE                                    AUTHOR                    YEAR")
print("-" * 80)
for c in rows:
    print(str(c[0]).ljust(4), str(c[1])[:40].ljust(40), str(c[2])[:25].ljust(25), c[3])
print("\ntotal books:", len(rows))

con.close()
