import time
from pytube import YouTube, Playlist
from pydub import AudioSegment
from pydub.playback import play
import subprocess
from random import randint
import multiprocessing

instances = []
title = ""


def download_audio_stream(video_url):
    try:
        # Converts the url to a manageable data type and extracts the audio stream
        video = YouTube(video_url)
        audio_stream = video.streams.filter(only_audio=True).first()
        if audio_stream:
            return audio_stream.url
        else:
            print(f"No audio stream found for: {video_url}")
    except Exception as e:
        print(f"Error downloading audio: {str(e)}")
    return None


# Since the audio is extracted as a m4a file, you must convert it to a manageable file type
def convert_to_wav(input_path, output_path):
    subprocess.run(['ffmpeg', '-y', '-i', input_path, '-ac', '2', '-ar', '44100', output_path],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


'''
def play_audio_from_playlist(playlist_url):
    # Constructs a list of all of the video urls from the playlist url
    playlist = Playlist(playlist_url)
    video_urls = [video.watch_url for video in playlist.videos]

    for url in video_urls:
        audio_url = download_audio_stream(url)
        if audio_url:
            # Makes a temporary file to hold the audio for the song that is being used
            print(f"Converting {url} to WAV...")
            temp_wav_file = 'temp.wav'
            convert_to_wav(audio_url, temp_wav_file)

            # Play the converted wav file
            audio = AudioSegment.from_wav(temp_wav_file)
            print(f"Playing audio from: {url}")
            play(audio)
'''

'''
def play_random_audio_in_playlist(playlist_url):
    global instances
    print(instances)

    # Constructs a list of all of the video urls from the playlist url
    playlist = Playlist(playlist_url)
    video_urls = [video.watch_url for video in playlist.videos]

    # Gets a random number from 0 to the length of the playlist
    rand_index = randint(0, (len(playlist) - 1))
    print(rand_index)

    audio_url = download_audio_stream(video_urls[rand_index])
    if audio_url:
        # Convert the m4a file into a wav file
        print(f"Converting {video_urls[rand_index]} to WAV...")
        temp_wav_file = 'temp.wav'
        convert_to_wav(audio_url, temp_wav_file)

        # Play the converted wav file
        audio = AudioSegment.from_wav(temp_wav_file)
        print(f"Playing audio from: {video_urls[rand_index]}")
        global title
        title = YouTube(video_urls[rand_index]).title
        print(title)

        playback_process_instance = multiprocessing.Process(target=play, args=(audio, ))
        instances.append(playback_process_instance)
        playback_process_instance.start()

        print(instances)


        # Stop the playback

        # if instances:
            # time.sleep(5)
            # stop_playback(playback_process_instance)

        '''


def send_audio_file(playlist_url):
    # Constructs a list of all of the video urls from the playlist url
    playlist = Playlist(playlist_url)
    video_urls = [video.watch_url for video in playlist.videos]

    # Gets a random number from 0 to the length of the playlist
    rand_index = randint(0, (len(playlist) - 1))
    print(rand_index)

    audio_url = download_audio_stream(video_urls[rand_index])
    if audio_url:
        # Convert the m4a file into a wav file
        print(f"Converting {video_urls[rand_index]} to WAV...")
        temp_wav_file = 'temp.wav'
        convert_to_wav(audio_url, temp_wav_file)

    global title
    title = YouTube(video_urls[rand_index]).title
    print(title)

    return temp_wav_file


'''def stop_playback(instance):
    global instances
    multiprocessing.Process.terminate(self=instance)
    instances.pop()
    '''

if __name__ == "__main__":
    # Provide the URL of the YouTube playlist
    playlist_url = "https://www.youtube.com/playlist?list=PLWg_-lbE2WgqVFgAzq4vtPg0FParxXONR"
    users_playlist_url = input("Enter the URL to the YouTube playlist you want to play with: ")

    if users_playlist_url == "":
        users_playlist_url = playlist_url

    play_random_audio_in_playlist(users_playlist_url)

