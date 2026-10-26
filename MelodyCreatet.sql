DROP TABLE IF EXISTS Song
DROP TABLE IF EXISTS Playlist
DROP TABLE IF EXISTS Playing
DROP TABLE IF EXISTS Account
CREATE TABLE Song(
	SongID INTEGER PRIMARY KEY AUTOINCREMENT,
	SongName varchar(50) NOT NULL,
	Artist varchar(70),
	Audio BLOB NOT NULL,
	Genre varchar(20) NOT NULL,
	SubGenre varchar(20),
	Cover BLOB,
	Album varchar(40)
)
CREATE TABLE Playlist(
	PlaylistName varchar(70) NOT NULL,
	SongID int NOT NULL,
	OwnID int NOT NULL,
	CONSTRAINT PlayPK PRIMARY KEY (PlaylistName, SongID),
	CONSTRAINT OwnerToPlayFK FOREIGN KEY(OwnID)
	REFERENCES Account(OwnID)
	CONSTRAINT SongstoPlayFK FOREIGN KEY (SongID)
	REFERENCES Song(SongID)
)
CREATE TABLE Playing(
	PlaylistName varchar(70) NOT NULL,
	SongID int NOT NULL,
	Audio BLOB NOT NULL,
	Cover BLOB,
	CONSTRAINT PlayingPK PRIMARY KEY(PlaylistName, SongID),
	CONSTRAINT PlayFK FOREIGN KEY(PlaylistName)
	REFERENCES Playlist(PlaylistName),
	CONSTRAINT SongFK FOREIGN KEY(SongID)
	REFERENCES SongID
)
CREATE TABLE Account(
	OwnID INTEGER PRIMARY KEY AUTOINCREMENT,
	UserName varchar(30) NOT NULL,
	Email varchar(40),
	FName varchar(20),
	LName varchar(20),
	CONSTRAINT MustBeEmail CHECK(Email LIKE '%@%')
)
SELECT * FROM Account 
SELECT * FROM Song
SELECT * FROM Playlist 
--dummy data creation time
INSERT INTO Account (UserName,Email, FName, LName) VALUES ('JMerriman', 'jordan@fakeemail.com', 'Jordan', 'Merriman')
INSERT INTO Account (UserName,Email, FName, LName) VALUES('LilTim', 'timthesmall@fakeemail.com', 'Timothy', 'Smallman')
INSERT INTO Account (UserName,Email, FName, LName) VALUES('BanielDeerman', 'banielthedeer@fakeemail.com', 'Baniel', 'Venison')
--Use the python parse into blob code in our git to make songs
INSERT INTO Playlist(PlaylistName, SongID, OwnID) VALUES ('Speakeasy List', 1, 1)
INSERT INTO Playlist(PlaylistName, SongID, OwnID) VALUES ('Speakeasy List', 2, 1)
INSERT INTO Playlist(PlaylistName, SongID, OwnID) VALUES ('Speakeasy List', 3, 1)
INSERT INTO Playlist(PlaylistName, SongID, OwnID) VALUES ('Speakeasy List', 4, 1)
INSERT INTO Playlist(PlaylistName, SongID, OwnID) VALUES ('Speakeasy List', 5, 1)
INSERT INTO Playlist(PlaylistName, SongID, OwnID) VALUES ('Classic Rocks, Like Coal', 6, 1)
INSERT INTO Playlist(PlaylistName, SongID, OwnID) VALUES ('Classic Rocks, Like Coal', 7, 1)
INSERT INTO Playlist(PlaylistName, SongID, OwnID) VALUES ('Classic Rocks, Like Coal', 8, 1)
INSERT INTO Playlist(PlaylistName, SongID, OwnID) VALUES ('Classic Rocks, Like Coal', 9, 1)
INSERT INTO Playlist(PlaylistName, SongID, OwnID) VALUES ('Classic Rocks, Like Coal', 10, 1)
--should keep going but I want to make the outline
DROP VIEW IF EXISTS Playlists_View
CREATE VIEW Playlists_View AS
SELECT
	PlaylistName,
	SongID 
FROM
	Playlist
--
DROP VIEW IF EXISTS SongList
CREATE VIEW SongList AS
SELECT 
	SongID,
	SongName,
	Artist,
	Audio,
	Genre,
	SubGenre,
	Cover,
	Album
FROM
	Song
--
DROP VIEW IF EXISTS SongPlay
CREATE VIEW SongPlay AS 
SELECT
	p.PlaylistName,
	p.SongID,
	S.SongName
FROM 
	Playlist p
LEFT JOIN 
	Song s
ON
	p.SongID = s.SongID
GROUP BY 
	p.PlaylistName,
	p.SongID
--
SELECT 
	* 
FROM
	SongPlay
