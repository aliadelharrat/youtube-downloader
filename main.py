import tkinter as tk
from tkinter import ttk, messagebox
from pytubefix import YouTube, Playlist
from pytubefix.cli import on_progress

# --- App setup ---
root = tk.Tk()
root.title("YouTube Downloader")
root.geometry("600x300")
root.configure(bg="#17313E")

# Color palette
bgColor = "#17313E"
fgColor = "#415E72"
primaryAccentColor = "#C5B0CD"
secondaryAccentColor = "#F3E2D4"

# --- Download functions ---
def download_video():
    url = video_url_input.get()
    if not url:
        messagebox.showerror("Error", "Video URL is required!")
        return

    try:
        yt = YouTube(url, on_progress_callback=on_progress)
        fmt = combo_video.get()
        print(f"[{fmt}]: Downloading video '{yt.title}'")

        if fmt == "M4A":
            ys = yt.streams.get_audio_only()
        else:  # MP4
            ys = yt.streams.get_highest_resolution()

        ys.download()
        messagebox.showinfo("Done", "Download video completed")
    except Exception:
        messagebox.showerror("Error", "Video can not be downloaded")

    video_url_input.delete(0, tk.END)


def download_playlist():
    url = playlist_url_input.get()
    if not url:
        messagebox.showerror("Error", "Playlist URL is required!")
        return

    try:
        pl = Playlist(url)
        fmt = combo_playlist.get()
        print(f"[{fmt}]: Downloading playlist '{pl.title}'")

        for video in pl.videos:
            if fmt == "M4A":
                ys = video.streams.get_audio_only()
            else:  # MP4
                ys = video.streams.get_highest_resolution()
            ys.download()
            print(f"[{fmt}]: '{video.title}' downloaded successfully!")

        messagebox.showinfo("Done", "Download playlist completed")
    except Exception:
        messagebox.showerror("Error", "Playlist can not be downloaded")

    playlist_url_input.delete(0, tk.END)


# --- UI Layout ---

# Video frame
video_frame = ttk.LabelFrame(root, text="Video")
video_frame.pack(fill="x", padx=10, pady=10)

ttk.Label(video_frame, text="URL:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
video_url_input = ttk.Entry(video_frame, width=50)
video_url_input.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(video_frame, text="Format:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
combo_video = ttk.Combobox(video_frame, values=["M4A", "MP4"], width=10)
combo_video.current(0)
combo_video.grid(row=1, column=1, padx=5, pady=5, sticky="w")

download_video_button = ttk.Button(video_frame, text="Download Video", command=download_video)
download_video_button.grid(row=2, column=0, columnspan=2, pady=10)

# Playlist frame
playlist_frame = ttk.LabelFrame(root, text="Playlist")
playlist_frame.pack(fill="x", padx=10, pady=10)

ttk.Label(playlist_frame, text="URL:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
playlist_url_input = ttk.Entry(playlist_frame, width=50)
playlist_url_input.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(playlist_frame, text="Format:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
combo_playlist = ttk.Combobox(playlist_frame, values=["M4A", "MP4"], width=10)
combo_playlist.current(0)
combo_playlist.grid(row=1, column=1, padx=5, pady=5, sticky="w")

download_playlist_button = ttk.Button(playlist_frame, text="Download Playlist", command=download_playlist)
download_playlist_button.grid(row=2, column=0, columnspan=2, pady=10)

# --- Start app ---
root.mainloop()
