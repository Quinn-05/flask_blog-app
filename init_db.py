import sqlite3
conn = sqlite3.connect("database.db")
with open("schema.sql","r") as f:
    conn.executescript(f.read())
conn.execute("INSERT INTO posts (title, content) VALUES (?,?)",
             ("Welcome!", "Your Flask blog is live. Create, edit, and delete posts."))
conn.commit()
conn.close()
print("database.db initialized.")
