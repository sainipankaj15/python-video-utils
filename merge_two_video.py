import subprocess
import os
import tempfile

def merge_videos_no_reencode(video1, video2, output):
    """
    Merge two videos without re-encoding (no quality loss).
    Both videos must have same codec, resolution, fps, audio format.
    """

    # Create temporary file list
    with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
        f.write(f"file '{os.path.abspath(video1)}'\n")
        f.write(f"file '{os.path.abspath(video2)}'\n")
        file_list_path = f.name

    try:
        command = [
            "ffmpeg",
            "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", file_list_path,
            "-c", "copy",
            output
        ]

        subprocess.run(command, check=True)
        print("✅ Videos merged successfully without re-encoding")

    finally:
        os.remove(file_list_path)


# Example usage
merge_videos_no_reencode(
    "video14_P1.mp4",
    "video14_P2.mp4",
    "video14.mp4"
)
