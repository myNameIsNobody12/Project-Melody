DROP TABLE IF EXISTS Song
DROP TABLE IF EXISTS Playlist
DROP TABLE IF EXISTS Playing
DROP TABLE IF EXISTS Account
CREATE TABLE Song(
	SongID int IDENTITY(100,1),
	SongName varchar(50) NOT NULL,
	Link varchar(2083) NOT NULL,
	Genre varchar(20) NOT NULL,
	SubGenre varchar(20),
	Cover varbinary(max),
	CONSTRAINT SongPK PRIMARY KEY(SongID)
)
CREATE TABLE Playlist(
	PlaylistID int IDENTITY(100,1),
	PlaynlistName varchar(70),
	OwnID int NOT NULL,
	Description varchar(100)
	CONSTRAINT PlayPK PRIMARY KEY(PlaylistID),
	CONSTRAINT OwnerToPlayFK FOREIGN KEY(OwnID)
	REFERENCES Account(OwnID)
)
CREATE TABLE Playing(
	PlaylistID int NOT NULL,
	SongID int NOT NULL,
	Link varchar(2083) NOT NULL,
	Cover varbinary(max)
	CONSTRAINT PlayingPK PRIMARY KEY(PlaylistID, SongID),
	CONSTRAINT PlayFK FOREIGN KEY(PlaylistID)
	REFERENCES Playlist(PlaylistID),
	CONSTRAINT SongFK FOREIGN KEY(SongID),
	REFERENCES SongID
)
CREATE TABLE Account(
	OwnID int IDENTITY(100,1),
	UserName varchar(30) NOT NULL,
	Email varchar(40),
	FName varchar(20),
	LName varchar(20),
	CONSTRAINT AccountPK PRIMARY KEY(OwnID)
	CONSTRAINT MustBeEmail CHECK(Email LIKE '%@%')
)