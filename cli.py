import argparse
from gif_splitter import split_and_convert
from zip_exporter import export_zip
import os

def main():
    parser = argparse.ArgumentParser(description="Split video into GIFs")
    parser.add_argument("--input", required=True, help="Path to input video file" )
    parser.add_argument("--duration", type=int, help="GIF duration in seconds", default="5")
    parser.add_argument("--output", help="Output folder for GIFs", default="output_gifs")
    parser.add_argument("--zip", help="Optional ZIP filename", default="gifs.zip")
    parser.add_argument("--autodelete", action="store_true", help="Delete temp segments after conversion", default=True)

    args = parser.parse_args()

    gif_paths = split_and_convert(args.input, args.duration, args.output, args.autodelete)

    if args.zip:
        zip_path = os.path.join(args.output, args.zip)
        export_zip(gif_paths, zip_path)
        print(f"GIFs zipped to {zip_path}")
    else:
        print(f"{len(gif_paths)} GIFs created in {args.output}")

if __name__ == "__main__":
    main()