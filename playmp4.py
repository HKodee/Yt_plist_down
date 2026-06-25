import yt_dlp
import time

url = "https://www.youtube.com/watch?v=kBdlM6hNDAE&list=PLxCzCOWd7aiFAN6I8CuViBuCdJgiOkT2Y&index=1&t=3s"


ydl_opts = {
    'format': '136+140/18',
    'merge_output_format': 'mp4'
}

while True:
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        break
    except Exception as e:
        print("Download failed:", e)
        print("Retrying in 30 seconds...")
        time.sleep(30)