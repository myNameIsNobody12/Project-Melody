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
	Cover BLOB
)
CREATE TABLE Playlist(
	PlaylistID INTEGER PRIMARY KEY AUTOINCREMENT,
	PlaynlistName varchar(70),
	OwnID int NOT NULL,
	Description varchar(100),
	CONSTRAINT OwnerToPlayFK FOREIGN KEY(OwnID)
	REFERENCES Account(OwnID)
)
CREATE TABLE Playing(
	PlaylistID int NOT NULL,
	SongID int NOT NULL,
	Audio BLOB NOT NULL,
	Cover BLOB,
	CONSTRAINT PlayingPK PRIMARY KEY(PlaylistID, SongID),
	CONSTRAINT PlayFK FOREIGN KEY(PlaylistID)
	REFERENCES Playlist(PlaylistID),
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
SELECT * FROM Song
--dummy data creation time
INSERT INTO Account (UserName,Email, FName, LName) VALUES ('JMerriman', 'jordan@fakeemail.com', 'Jordan', 'Merriman')
INSERT INTO Account (UserName,Email, FName, LName) VALUES('LilTim', 'timthesmall@fakeemail.com', 'Timothy', 'Smallman')
INSERT INTO Account (UserName,Email, FName, LName) VALUES('BanielDeerman', 'banielthedeer@fakeemail.com', 'Baniel', 'Venison')
--Use the python parse into blob code in our git to make songs
