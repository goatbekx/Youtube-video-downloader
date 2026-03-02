from fastapi import FastAPI, BackgroundTasks, HTTPException
import yt_dlp
from pydantic import BaseModel, HttpUrl

app = FastAPI()

class Download_Request(BaseModel):
    url: HttpUrl
    format_type: str
    quality: str = '720'

def validate_link(video_url: str):
    try:
        with yt_dlp.YoutubeDL({"quiet": True, "noplaylist": True}) as ydl:
            info = ydl.extract_info(video_url, download=False)
            if not info:
                return None
            return info.get("title", "Unknown Title")
    except Exception:
        return None


def handle_download_logic(video_url: str, format_type: str, quality: str):
    ydl_opts = {
        'outtmpl': '%(title)s.%(ext)s',
        'noplaylist': True,
        'no_warnings': True,
        'ffmpeg_location': 'C:/ffmpeg/bin', 
    }

    if format_type.lower() == "audio":
        ydl_opts['format'] = 'bestaudio/best'
        ydl_opts["postprocessors"] = [{ 
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": '192',
        }]
        ydl_opts['outtmpl'] = '%(title)s.mp3'

    elif format_type.lower() == "video":
        ydl_opts['format'] = f'bestvideo[height<={quality}]+bestaudio/best'
        ydl_opts['merge_output_format'] = 'mp4'
        ydl_opts['postprocessor_args'] = ['-c:v', 'copy', '-c:a', 'aac']

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([video_url])
    except Exception as e:
        print(f"❌ Background Error: {e}")

@app.post('/download')
async def start_download_endpoint(request: Download_Request, backgroundtasks: BackgroundTasks):
    url_str = str(request.url)
    video_title = validate_link(url_str)

    if not video_title:
        raise HTTPException(
            status_code=400, 
            detail="❌ Error: Invalid link, private video, or YouTube returned no data."
        )
    
  
    backgroundtasks.add_task(handle_download_logic, url_str, request.format_type, request.quality)

    return {
        "status": "Success",
        "message": f"Download started for: {video_title}",
        "url": url_str
    }
    

