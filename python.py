import yt_dlp
videos=[
    {"name":"video 1","url": "https://www.youtube.com/shorts/i6GC57gryc8"},
    {"name":"video 2","url": "https://www.youtube.com/shorts/dN1AjxeUf_U"},
    {"name":"video 3","url": "https://www.youtube.com/shorts/tJgr_YqDE3k"},
]
for video in videos:
    print(f"Downloading: {video['name']}")
    ydl_opts = {
        'outtmpl': f"{video['name']}.%(ext)s",
        'format': 'best'
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([video["url"]])
            print("Downloaded: {video['name']}")
    except Exception as e:
        print("Failed: {video['name']} - {e}")
import zipfile
import os
zip_filename = "all_videos.zip"
with zipfile.ZipFile(zip_filename, 'w') as zipf:
    for video in videos:
        for file in os.listdir('.'):
            if file.startswith(video['name']):
                zipf.write(file)
print("All videos zipped into:{zip_filename}")