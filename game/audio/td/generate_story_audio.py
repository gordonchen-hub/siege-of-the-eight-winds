"""Generate deterministic story dialogue, thunder, and sorrow WAV assets."""

from pathlib import Path
import math
import random
import struct
import wave


ROOT = Path(__file__).resolve().parent


def clamp(value):
    return max(-1.0, min(1.0, value))


def write_mono(name, rate, samples):
    with wave.open(str(ROOT / name), "wb") as output:
        output.setnchannels(1)
        output.setsampwidth(2)
        output.setframerate(rate)
        output.writeframes(b"".join(struct.pack("<h", int(clamp(sample) * 32767)) for sample in samples))


def write_stereo(name, rate, samples):
    with wave.open(str(ROOT / name), "wb") as output:
        output.setnchannels(2)
        output.setsampwidth(2)
        output.setframerate(rate)
        frames = []
        for left, right in samples:
            frames.append(struct.pack("<hh", int(clamp(left) * 32767), int(clamp(right) * 32767)))
        output.writeframes(b"".join(frames))


def dialogue_tick():
    rate = 32000
    duration = 0.052
    rng = random.Random(90415)
    samples = []
    filtered = 0.0
    for index in range(int(rate * duration)):
        t = index / rate
        envelope = math.exp(-68.0 * t)
        filtered = filtered * 0.72 + rng.uniform(-1.0, 1.0) * 0.28
        tone = math.sin(2.0 * math.pi * 720.0 * t) + 0.32 * math.sin(2.0 * math.pi * 1080.0 * t)
        samples.append((tone * 0.075 + filtered * 0.035) * envelope)
    write_mono("dialogue_tick.wav", rate, samples)


def story_thunder():
    rate = 32000
    duration = 5.2
    rng = random.Random(91503)
    samples = []
    low_noise = 0.0
    mid_noise = 0.0
    bursts = ((0.04, 0.24, 0.90), (0.52, 0.42, 0.72), (1.34, 0.76, 0.48), (2.55, 1.20, 0.28))
    for index in range(int(rate * duration)):
        t = index / rate
        noise = rng.uniform(-1.0, 1.0)
        low_noise = low_noise * 0.992 + noise * 0.008
        mid_noise = mid_noise * 0.935 + noise * 0.065
        value = 0.0
        for start, length, strength in bursts:
            local = t - start
            if 0.0 <= local <= length * 4.0:
                attack = min(1.0, local / 0.018)
                decay = math.exp(-local / length)
                crack = mid_noise * (0.72 if local < 0.18 else 0.25)
                rumble = low_noise * 8.5 + math.sin(2.0 * math.pi * (34.0 + strength * 9.0) * t) * 0.10
                value += (crack + rumble) * attack * decay * strength
        tail = math.exp(-max(0.0, t - 1.6) / 2.4)
        value += low_noise * 3.2 * tail
        samples.append(math.tanh(value * 1.55) * 0.78)
    write_mono("story_thunder.wav", rate, samples)


def sorrow_music():
    rate = 22050
    duration = 16.0
    chords = (
        (220.00, 261.63, 329.63),
        (174.61, 220.00, 261.63),
        (196.00, 246.94, 293.66),
        (164.81, 220.00, 261.63),
    )
    bass = (110.00, 87.31, 98.00, 82.41)
    melody = (440.00, 392.00, 329.63, 293.66, 261.63, 329.63, 293.66, 246.94,
              220.00, 261.63, 329.63, 392.00, 349.23, 329.63, 293.66, 261.63)
    samples = []
    total = int(rate * duration)
    for index in range(total):
        t = index / rate
        chord_index = int(t // 4.0) % len(chords)
        local_chord = t % 4.0
        swell = 0.58 + 0.42 * math.sin(math.pi * local_chord / 4.0) ** 2
        pad_left = 0.0
        pad_right = 0.0
        for note_index, frequency in enumerate(chords[chord_index]):
            pad_left += math.sin(2.0 * math.pi * frequency * t + note_index * 0.21)
            pad_right += math.sin(2.0 * math.pi * frequency * t + note_index * 0.31)
            pad_left += 0.18 * math.sin(2.0 * math.pi * frequency * 2.0 * t)
            pad_right += 0.18 * math.sin(2.0 * math.pi * frequency * 2.0 * t + 0.18)
        pad_left *= 0.052 * swell
        pad_right *= 0.052 * swell

        low = math.sin(2.0 * math.pi * bass[chord_index] * t) * 0.095
        beat = int(t) % len(melody)
        local_beat = t % 1.0
        piano_envelope = math.exp(-2.9 * local_beat) * min(1.0, local_beat / 0.018)
        piano_frequency = melody[beat]
        piano = (math.sin(2.0 * math.pi * piano_frequency * t) +
                 0.30 * math.sin(2.0 * math.pi * piano_frequency * 2.0 * t) +
                 0.12 * math.sin(2.0 * math.pi * piano_frequency * 3.0 * t)) * 0.105 * piano_envelope

        edge = min(1.0, t / 0.55, (duration - t) / 0.55)
        left = (pad_left + low + piano * 0.86) * edge
        right = (pad_right + low * 0.94 + piano) * edge
        samples.append((left, right))
    write_stereo("music_sorrow.wav", rate, samples)


if __name__ == "__main__":
    dialogue_tick()
    story_thunder()
    sorrow_music()
