# Project Melody

## **Description:**

This project aimed to build an open sourced music app using SQLite 3 to locally store audio files and play them within the app. This is still a prototype and has two different versions, the current SQLite integrated version labeled PythonProject with a working template database, and a version labeled PythonCode that uses music folder with additional functionalities we planned to implement. Additionally ParseBlob holds code that allows the user to add their own music to the server or make their own.

## **Requirements:**

For this project most of the libraries needed are found in python natively, however users will have to install the kivy, kivymd, and plyer libraries, if these are not already on your computer you can add them using the following commands:

```
pip install kivy
pip install kivymd
pip install plyer
```

## **Database Version:**

This version uses SQLite 3 to host the songs, to run it simply run the project itself and it will do the work because it will find the “Melody.db” file in the folder, please do not rename the database file without fixing the python script. 

### *How to add more songs:*

Using ParseBlob, change the file path shown to the file path of Melody.db then write the necessary information into the variable declarations, in future iterations this would be integrated into the main app so that it would be more user friendly.

## **Original Project Goals**

The accompanying Requirements.md describes broader intended features, including database-backed song libraries, playback controls, wireless music transfer, cover art, playlists, genre/subgenre recommendations, offline playback, library and playlist search, and a customizable interface. These are project goals and should not be interpreted as all being implemented in the current prototypes.  
