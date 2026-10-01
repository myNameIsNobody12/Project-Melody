import sqlite3

#connect to db
conn = sqlite3.connect('C:/Users/jorda/AppData/Roaming/DBeaverData/workspace6/MelodySampleIdea/Scripts/Melody') #replace whats in quotes to your database path
cursor = conn.cursor()
#values that are char since these go easy into sql
Name = 'sample'
Artist = 'sample'
Genre = 'sample'
SubGenre = 'sample'
#get the files, replace the c: to whatever your paths are
mp3_path = "C:\SamplePath"
cover_path = "C:\SamplePath"
with open(mp3_path, "rb") as file:
    blob_data = file.read()
with open(cover_path, "rb") as file:
    blob_data2 = file.read()
# out the blobs in
cursor.execute( "INSERT INTO Song (SongName, Artist, Audio, Genre, SubGenre, Cover) VALUES (?, ?, ?, ?, ?, ?)",
    (Name, Artist, blob_data, Genre, SubGenre, blob_data2)
)
conn.commit()
conn.close()
print("MP3 converted to BLOB and saved successfully!")
