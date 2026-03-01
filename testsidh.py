import os
from pytubefix import Playlist

def download_youtube_playlist(playlist_url, save_path):
    # Create the directory if it doesn't exist
    if not os.path.exists(save_path):
        os.makedirs(save_path)

    try:
        pl = Playlist(playlist_url)
        print(f"--- Playlist Found: {pl.title} ---")
        
        for video in pl.videos:
            try:
                # 1. Get the stream object first
                stream = video.streams.get_highest_resolution()
                
                # 2. Define the expected filename
                # default_filename handles characters that are invalid in file systems
                file_name = stream.default_filename
                full_path = os.path.join(save_path, file_name)

                # 3. Check if file already exists
                if os.path.exists(full_path):
                    print(f"Skipping: '{video.title}' already exists.")
                    continue

                print(f"Starting download: {video.title}")
                stream.download(output_path=save_path)
                print(f"Successfully downloaded: {video.title}")
                
            except Exception as e:
                print(f"Error processing {video.title}: {e}")

        print("\n--- All downloads finished! ---")

    except Exception as e:
        print(f"Failed to load playlist: {e}")

# --- CONFIGURATION ---
URL = "https://youtube.com/playlist?list=PLpy-jTYSxgTZK8xEwZYuAoVRltlbu_uan&si=D0_jwPqTpnZ0aT8e"
FOLDER = "./downloads"

if __name__ == "__main__":
    download_youtube_playlist(URL, FOLDER)
