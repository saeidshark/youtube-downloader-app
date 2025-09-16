import yt_dlp

def download_vid(url, save_path='your path on computer'):
    ydl_opts = {
        'x': f'{save_path}/%(title)s.%(ext)s',
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

if __name__ == "__main__":
    video_url = input("Enter YouTube video URL: ")
    download_vid(video_url)