"""Voice effects for individual recordings. File conversion uses FFmpeg."""
from pathlib import Path
import subprocess

import numpy as np


def chorus2(samples, rate):
    """GoldWave Flanger, Chorus 2 preset. Input and output are mono samples."""
    samples = np.asarray(samples, dtype=float)
    i = np.arange(len(samples))
    t = i / rate
    vibrato = 0.5 + 0.5 * np.sin(2 * np.pi * 0.600 * t)
    tremolo = 0.5 + 0.5 * np.sin(2 * np.pi * 0.100 * t)
    delay_ms = 41.0 + 14.0 * vibrato

    # The delayed voice starts one sample later in the reference recordings.
    delayed = np.interp(i - 1 - rate * delay_ms / 1000, i, samples, left=0)
    return 0.60 * samples + 0.70 * (1 - 0.40 * tremolo) * delayed


def chorus2_wav(source, file_destination):
    """Write a separate 48 kHz, 24-bit mono WAV. Accept MP3-in-WAV sources too."""
    source = Path(source)
    target = Path(file_destination)
    if target.suffix.lower() != '.wav':
        raise ValueError('Chorus 2 output must be a WAV file')
    if target.exists() and target.samefile(source):
        raise ValueError('Choose a separate file for the processed voice')
    if any(part.lower() == 'data' for part in target.resolve().parts):
        raise ValueError('Use DataFolder to publish processed recordings to DATA')

    rate = 48000
    raw = subprocess.check_output([
        'ffmpeg', '-v', 'error', '-nostdin', '-i', str(source),
        '-ac', '1', '-ar', str(rate), '-f', 'f32le', '-',
    ])
    samples = np.frombuffer(raw, dtype='<f4')
    if not samples.size:
        raise ValueError(f'Empty recording: {source}')

    processed = chorus2(samples, rate)
    peak = np.max(np.abs(processed))
    if peak > 1:
        processed /= peak

    target.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([
        'ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(rate),
        '-ac', '1', '-i', '-', '-c:a', 'pcm_s24le', str(target),
    ], input=processed.astype('<f4').tobytes(), check=True)
    return target
