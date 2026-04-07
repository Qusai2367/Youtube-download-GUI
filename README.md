# My Downloader

A simple Python script to download YouTube videos and playlists using yt-dlp.

## Features

- Downloads videos in MP4 format at 720p quality
- Supports both single videos and playlists
- Merges video and audio streams automatically
- Saves files to a `download` folder organized by playlist title

## Installation

1. Clone or download this repository.
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

This will install `yt-dlp` and other dependencies.

## Usage

Run the script:

```bash
python main.py
```

Or if installed as a package:

```bash
lib
```

Enter the YouTube video or playlist URL when prompted. The download will start and save files to the `download` folder.

## Requirements

- Python 3.6+

## Troubleshooting

- Ensure FFmpeg is available (included via imageio-ffmpeg)
- Check internet connection
- Make sure the URL is valid and accessible

## License

This project is for educational purposes only. Please respect YouTube's terms of service.