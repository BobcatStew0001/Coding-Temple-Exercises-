import sqlite3
from urllib import error

connection = sqlite3.connect('music_db')
connection.execute("PRAGMA foreign_keys = ON")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS artists (id INTEGER PRIMARY KEY AUTOINCREMENT, 
    name TEXT NOT NULL UNIQUE, genre TEXT)""")

more_artists = [("The Rolling Stones", "Rock"),
                  ("The Beatles", "Rock"),
                  ("Prince", "Rock"),
                  ("Prince", "Rock")] #Just skips this that's as built.
cursor.executemany("""INSERT OR IGNORE INTO artists (name, genre) VALUES (?, ?)""", more_artists)

cursor.execute("""
    CREATE TABLE IF NOT EXISTS albums (id INTEGER PRIMARY KEY AUTOINCREMENT, 
    title TEXT NOT NULL, year INTEGER, artist_id INTEGER, 
    FOREIGN KEY(artist_id) REFERENCES artists(id), UNIQUE(title, artist_id))""")

more_albums = [("Purple Rain", 1984, 3),
               ("Around the World in a Day", 1985, 3),
               ("A Hard Day's Night", 1964, 2),
               ("Abbey Road", 1969, 2),
               ("Some Girls", 1978, 1)] #Added both a None and a unreal id and got errors
try:
    cursor.executemany("""INSERT OR IGNORE INTO albums (title, year, artist_id) VALUES (?, ?, ?)""", more_albums)


except sqlite3.IntegrityError as error:
    print(f"Test -NULL title: {error}")


connection.commit()

cursor.execute("""SELECT albums.title, artists.name, albums.year, artists.genre FROM albums 
INNER JOIN artists ON albums.artist_id = artists.id""")


for album, name, year, genre in cursor.fetchall():
    print(f"Album: {album} by {name} Released in {year} Genre {genre}")



connection.close()