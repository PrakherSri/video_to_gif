import subprocess
import os
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

def run_ffmpeg_command(command: list, suppress_output: bool = True):
    """Run an FFmpeg or FFprobe command with optional output suppression."""
    try:
        if suppress_output:
            subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        else:
            subprocess.run(command, check=True)
    except subprocess.CalledProcessError as e:
        logging.error(f"Command failed: {' '.join(command)}")
        raise RuntimeError(f"FFmpeg error: {e}")

def get_video_duration(path: str) -> float:
    """Return the duration of a video in seconds using ffprobe."""
    try:
        result = subprocess.run([
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            path
        ], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=True)
        return float(result.stdout)
    except Exception as e:
        logging.error(f"Failed to get duration for {path}: {e}")
        raise

def ensure_dir(path: str):
    """Create directory if it doesn't exist."""
    os.makedirs(path, exist_ok=True)

def clean_file(path: str):
    """Delete a file if it exists."""
    try:
        if os.path.exists(path):
            os.remove(path)
    except Exception as e:
        logging.warning(f"Could not delete {path}: {e}")