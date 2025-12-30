import subprocess
import os

def convert_mkv_to_mp4_reencode(input_file, output_file=None):
    if output_file is None:
        output_file = input_file.replace(".mkv", ".mp4")

    command = [
        "ffmpeg",
        "-i", input_file,
        "-c:v", "libx264",
        "-c:a", "aac",
        "-strict", "experimental",
        output_file
    ]

    subprocess.run(command, check=True)
    print(f"Converted with re-encoding: {output_file}")


# Example usage
# for i in range(2, 14):
#     convert_mkv_to_mp4_reencode(f"video{i}.mkv")

convert_mkv_to_mp4_reencode("video14_P1.mkv")
convert_mkv_to_mp4_reencode("video14_P2.mkv")