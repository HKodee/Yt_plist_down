import yt_dlp

url = "https://www.youtube.com/watch?v=vz9wZkkhzGQ&list=PLYwpaL_SFmcBuhzJ1Die_GY3BDe3_N5O_&index=3"

ydl_opts = {
    "format": "bestvideo[height<=1080]+bestaudio/best"
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])