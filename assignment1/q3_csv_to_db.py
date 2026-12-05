import csv
import re
import sqlite3

con = sqlite3.connect("users.db")
cur = con.cursor()

cur.execute("""create table if not exists users(
    id integer primary key autoincrement,
    name text not null,
    email text unique not null,
    phone text,
    city text)""")

ok = 0
bad = 0

with open("users.csv", newline="", encoding="utf-8") as f:
    a = csv.DictReader(f)
    for b in a:
        n = b["name"].strip()
        e = b["email"].strip().lower()

        # skip empty name or wrong email
        if n == "" or not re.match(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$", e):
            print("skipped:", b)
            bad += 1
            continue

        try:
            cur.execute("insert into users(name, email, phone, city) values(?,?,?,?)",
                        (n, e, b["phone"], b["city"]))
            ok += 1
        except sqlite3.IntegrityError:
            # email already there
            print("duplicate email:", e)
            bad += 1

con.commit()
print("\ninserted:", ok, " skipped:", bad)

print("\nusers in database:")
for c in cur.execute("select id, name, email, city from users"):
    print(c)

con.close()
