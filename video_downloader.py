from tkinter import *
from tkinter import filedialog
from pytube import YouTube
from moviepy import VideoFileClip
from yt_dlp import YoutubeDL
import shutil



def download_video():
    url = url_entry.get().strip()
    file_path = path_label.cget("text")

    if not url:
        print("Please enter a YouTube URL")
        return

    if file_path == "Select the path to download":
        print("Please select a download folder")
        return

    ydl_opts = {
        "format": "bestvideo+bestaudio/best",
        "merge_output_format": "mp4",
        "outtmpl": f"{file_path}/%(title)s.%(ext)s", #title of the file
    }

    try:
        print("Downloading...")

        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        print("Download Complete")

    except Exception as e:
        print("Error:", e)


def get_path():
    path1=filedialog.askdirectory()
    #displays path location on widget
    path_label.config(text=path1)


root=Tk() 
root.title("Video downloader")
canvas1=Canvas(root,width=600,height=600)
canvas1.pack()

# app label
app_label=Label(root,text="Video downloader",fg='blue',font=('Arial',20))
canvas1.create_window(300,20,window=app_label)

#entry to accept video url
url_label=Label(root,text="Enter video URL")
url_entry=Entry(root)
canvas1.create_window(300,80,window=url_label)
canvas1.create_window(300,100,window=url_entry)

#path to download 
path_label=Label(root,text="select the path to download")
path_button=Button(root,text="Select path",command=get_path)
canvas1.create_window(300,150,window=path_label)
canvas1.create_window(300,170,window=path_button)

#download button
download1=Button(root,text='Download',command=download_video)
canvas1.create_window(300,250,window=download1)


root.mainloop()