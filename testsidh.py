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
                print(f"Starting download: {video.title}")
                # Filter for progressive streams to get video + audio in one file
                stream = video.streams.get_highest_resolution()
                stream.download(output_path=save_path)
                print(f"Successfully downloaded: {video.title}")
            except Exception as e:
                print(f"Error downloading {video.title}: {e}")

        print("\n--- All downloads finished! ---")

    except Exception as e:
        print(f"Failed to load playlist: {e}")

# --- CONFIGURATION ---
URL = "https://youtube.com/playlist?list=PLALyr3pNSR_aId2hp5vex_nnDA_x_1r1Y&si=jFvu2m5hlC1yZ8uk"
FOLDER = "./downloads"

if __name__ == "__main__":
    download_youtube_playlist(URL, FOLDER)