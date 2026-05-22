# Video Downloader Skill

| name | video-downloader |
|---|---|
| description | Downloads videos from various platforms (YouTube, Bilibili, etc.) with customizable quality and format options. Supports multiple quality settings (best, 1080p, 720p, 480p, 360p), multiple formats (mp4, webm, mkv), and audio-only downloads as MP3. |
| allowed-tools | Bash(python download_video.py*) |

## When Triggered

Use this skill when the user asks to:
- Download videos from YouTube, Bilibili, or other supported platforms
- Save online videos for offline viewing
- Extract audio from videos as MP3
- Get videos in specific quality or format

## Prerequisites

- Python 3.x installed
- `yt-dlp` will be automatically installed if missing

## Execution

### Basic Usage

```bash
python download_video.py <video_url>
```

### Options

| Option | Description | Default |
|---|---|---|
| `-o`, `--output` | Output directory for downloaded files | `./downloads` |
| `-q`, `--quality` | Video quality: best, 1080p, 720p, 480p, 360p, worst | `best` |
| `-f`, `--format` | Output format: mp4, webm, mkv | `mp4` |
| `-a`, `--audio-only` | Download only audio as MP3 | `false` |

### Examples

**Download video with default settings:**
```bash
python download_video.py "https://www.youtube.com/watch?v=example"
```

**Download in 720p quality:**
```bash
python download_video.py "https://www.youtube.com/watch?v=example" -q 720p
```

**Download audio only as MP3:**
```bash
python download_video.py "https://www.youtube.com/watch?v=example" -a
```

**Download to specific directory:**
```bash
python download_video.py "https://www.youtube.com/watch?v=example" -o ~/Videos
```

## Supported Platforms

- YouTube
- Bilibili
- Twitter
- Vimeo
- Instagram
- TikTok
- And many more (powered by yt-dlp)

## Output

- Downloaded video/audio files saved to the specified output directory
- Console output showing download progress, video title, duration, and uploader information

## Notes

- The script will automatically install `yt-dlp` if it's not already installed
- By default, the script does not download playlists (use yt-dlp directly if you need playlist support)
- Downloaded files are named using the video's original title
