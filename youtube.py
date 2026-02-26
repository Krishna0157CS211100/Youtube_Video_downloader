from pytubefix import YouTube
import tkinter as tk
from tkinter import filedialog

def download_video(url, save_path):
    try:
        yt = YouTube(url)
        streams = yt.streams.filter(progressive=True,file_extension="mp4")
        lowest_res_stream = streams.get_lowest_resolution()
        lowest_res_stream.download(output_path=save_path)
        print("Video downloaded successfully")
    except Exception as e:
        print(e)
url = 'https://www.youtube.com/watch?v=KSM9Pb-VhbI'
save_path = r"C:\Users\hp\Downloads\krishna"

download_video(url, save_path)
