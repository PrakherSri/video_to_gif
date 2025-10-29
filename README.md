# video_to_gif

Small CLI tool to split a video into multiple GIFs and optionally export them as a ZIP archive.

## Features
- Split input video into fixed-duration segments
- Convert each segment to GIF
- Optionally zip all generated GIFs
- VS Code launch configuration included for easy debugging

## Requirements
- Windows
- Python 3.8+
- ffmpeg available on PATH (used to split/convert video)
- Any Python dependencies required by `gif_splitter` / `zip_exporter` (not included here)

## Quick install
1. Open a terminal in the project folder:
   ```
   cd d:\MyLearning\video_to_gif
   ```
2. (Optional) Create and activate a virtual environment:
   ```
   python -m venv .venv
   .\.venv\Scripts\activate
   ```
3. Install any project dependencies (if a requirements file exists):
   ```
   pip install -r requirements.txt
   ```

## Usage
Run the CLI script:
```
python cli.py --input path\to\video.mp4 --duration 5 --output output_gifs --zip gifs.zip --autodelete
```
Options:
- `--input` (required) — path to the input video file
- `--duration` — GIF duration in seconds (default: 5)
- `--output` — output folder for GIFs (default: `output_gifs`)
- `--zip` — optional ZIP filename (default: `gifs.zip`)
- `--autodelete` — flag to delete temporary segments after conversion

After running, GIF files are created in the `--output` folder; if `--zip` is provided, a ZIP file will be created there.

## VS Code
A debug configuration is included at `.vscode/launch.json`. Use the "Run cli.py" configuration to run the script in the integrated terminal. You can add arguments in the configuration to test with a sample video.

## Notes / Known issues
- This README assumes `gif_splitter` and `zip_exporter` modules are available in the project.
- The CLI implementation currently has minor argument defaults that may be inconsistent (for example `--duration` default is set as a string and `--autodelete` uses `store_true` with `default=True`). Consider fixing those in `cli.py` if behavior differs from expectations.

## Contributing
Make changes in a feature branch, add tests if applicable, and open a PR.

## License
MIT
