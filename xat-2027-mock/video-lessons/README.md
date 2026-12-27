# Video lessons (English and Decision Making)

Sources for four narrated lessons, each about two minutes. The MP4 files (about 50 MB) are not stored here.

1. Voice model, in `kok/`: `npm pack kokoro-q8-shards@1.0.0 kokoro-js@1.2.1`, extract each into its own folder, join the six shards into `kok/model.onnx`, and unzip the `kokoro-onnx` wheel into `kok/pykx/` for its `config.json`. Needs `espeak-ng`, `onnxruntime`, `numpy`, `pillow` and `ffmpeg`.
2. Narration: `python3 tts.py 0` to `python3 tts.py 3`, in parallel.
3. Slides: `python3 render.py && node shoot.js`.
4. Videos: `python3 make.py 1` to `python3 make.py 4`.

All lesson text is in `lessons.py`.

## Longer lessons

`long/` holds four lessons of four to six minutes each on how to make a decision: understand the situation, weigh what matters, choose between the last two options, and one full practice case. The text is in `v5.py` to `v8.py`. The steps are the same, except for the narration: create empty files `v5.ready` to `v8.ready`, make a `wav/` folder, then run `python3 worker.py` and after it `python3 worker8.py`, four of each in parallel. Build the videos with `python3 make.py 5` to `8`.
