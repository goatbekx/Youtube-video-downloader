import yt_dlp
import os

def showAdd():
    print("ADD")

def download_video():

    video_url = input("Paste your youtube link here: ")

    print('Validating link...')

    try:
        with yt_dlp.YoutubeDL({"quiet": True}) as ydl:
            info = ydl.extract_info(url=video_url, download=False)

            if not info:
                print("❌ Error: YouTube returned no data. Check the link.")
                return
            
            title = info.get("title", "Unknown Title")
            print(f"✅ Video found: {title}")
    
    except Exception as e:
        print(f"❌ Error: Invalid link or private video.")
        return
    

    print("\nWhat do you want to download?")
    print("1. Video (MP4)")
    print("2. Audio only (MP3)")
    choice = input("Enter 1 or 2: ")

    ydl_opts = {
        'outtmpl': '%(title)s.%(ext)s',
        'noplaylist': True,
        'no_warnings': True,
    }

    if choice == "1":
        print("\nSelect Video Quality:")
        print("1. Best available")
        print("2. 1080p")
        print("3. 720p")
        quality = input("Enter 1, 2, or 3: ")

        if quality == '2':
            ydl_opts['format'] = 'bestvideo[height<=1080]+bestaudio/best[height<=1080]'
        elif quality == '3':
            ydl_opts['format'] = 'bestvideo[height<=720]+bestaudio/best[height<=720]'
        else:
            ydl_opts['format'] = 'bestvideo+bestaudio/best'


        ydl_opts["merge_output_format"] = 'mp4'

        ydl_opts['postprocessor_args'] = [
            '-c:v', 'copy', 
            '-c:a', 'aac',  
            '-b:a', '192k'  
        ]

    elif choice == "2":
        print("\n🎵 Setting up audio extraction...")
        ydl_opts['format'] = 'bestaudio/best'

        ydl_opts["postproccesors"] = [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": '192',
        }]

        ydl_opts['outtmpl'] = '%(title)s.mp3'

    else:
        print("Invalid choice. Try again")
        return
    
    showAdd()
    print("\nStarting download... Please wait ⏳")

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([video_url])
        
        current_folder = os.getcwd()
        print(f"\n✅ Success! File saved to: {current_folder}")

    except Exception as e:
        print(f"\n❌ An unexpected error occurred during download: {e}")


if __name__ == "__main__":
    download_video()
