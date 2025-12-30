# Python Video Utils

A small collection of Python scripts for common video tasks like MKV → MP4 conversion and merging videos using FFmpeg.

## Features
- **MKV to MP4 Conversion**: Quickly convert MKV files to MP4 format using FFmpeg.
- **Merge Videos**: Merge two or more video files into one using FFmpeg.

## Requirements
- [Python 3.x](https://www.python.org/)
- [FFmpeg](https://ffmpeg.org/) (must be installed and available in your system PATH)

## Scripts


### 1. mkv_to_mp4.py
Convert MKV files to MP4 format.

**Usage:**
Edit the script and specify your input file names in the code. For example:
```python
convert_mkv_to_mp4_reencode("your_video.mkv")
```
Then run:
```bash
python mkv_to_mp4.py
```


### 2. merge_two_video.py
Merge two video files into one.

**Usage:**
Edit the script and specify your input and output file names in the code. For example:
```python
merge_videos_no_reencode("input1.mp4", "input2.mp4", "output.mp4")
```
Then run:
```bash
python merge_two_video.py
```

## Installation
1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/python-video-utils.git
   cd python-video-utils
   ```
2. Make sure FFmpeg is installed and accessible from your command line.
