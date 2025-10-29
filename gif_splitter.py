import os, math, subprocess
from typing import List
import utils

FFPROBE_PATH = r"d:\ffmpeg\bin\ffprobe.exe"
FFMPEG_PATH = r"d:\ffmpeg\bin\ffmpeg.exe"


def get_video_duration(path: str) -> float:
    result = subprocess.run([
        FFPROBE_PATH, "-v", "error", "-show_entries",
        "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", path
    ], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=True, timeout=60)
    return float(result.stdout.decode().strip())

def split_and_convert(input_path: str, duration: int, output_dir: str, auto_delete: bool = True) -> List[str]:
    os.makedirs(output_dir, exist_ok=True)
    total_duration = get_video_duration(input_path)
    total_chunks = math.ceil(total_duration / duration)
    gif_paths = []

    for i in range(total_chunks):
        start = i * duration
        segment_path = os.path.join(output_dir, f"segment_{i}.mp4")
        gif_path = os.path.join(output_dir, f"gif_{i}.gif")

        subprocess.run([
            FFMPEG_PATH, "-ss", str(start), "-t", str(duration),
            "-i", input_path, "-c", "copy", segment_path
        ], check=True, timeout=3000)

        
        subprocess.run([
            FFMPEG_PATH, "-i", segment_path,
            "-vf", "fps=10,scale=320:-1:flags=lanczos",
            gif_path
        ], check=True, timeout=60)

        gif_paths.append(gif_path)
        if auto_delete:
            os.remove(segment_path)

    return gif_paths