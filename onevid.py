import yt_dlp

url = "https://www.youtube.com/watch?v=JAkLCSGMRgE&list=PLxCzCOWd7aiFAN6I8CuViBuCdJgiOkT2Y&index=140&pp=iAQB"

ydl_opts = {
    "noplaylist": True,
    "format": "bestvideo+bestaudio"
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])