"""Utilities for working with media

Goals:
 - extract wav file from a video
 - save in appropriate location (temp location?)
 - return filename
"""
import subprocess
from tempfile import NamedTemporaryFile

import av

def extract_sound(video_filename):

    # Generate a filename for the temporary audio file
    with NamedTemporaryFile(suffix='.wav') as tf:
        wave_filename = tf.name

    with av.open(video_filename) as input_container:
        in_stream = input_container.streams.audio[0]

        with av.open(wave_filename, mode="w") as output_container:
            # Set the desired codec (e.g., 'pcm_s16le' for WAV, 'mp3' for MP3)
            out_stream = output_container.add_stream("pcm_s16le", rate=in_stream.rate)

            # Decode frames from the input, encode them to the new format, and mux
            for frame in input_container.decode(in_stream):
                for packet in out_stream.encode(frame):
                    output_container.mux(packet)

            # Flush any remaining buffered packets from the encoder
            for packet in out_stream.encode():
                output_container.mux(packet)
    return wave_filename


def assert_ffmpeg():
    # Check to see if ffmpeg runs
    try:
        subprocess.run(['ffmpeg', '-help'], check=True, stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False
    return True


def extract_sound_old(video_filename, ffmpeg_command):
    """Given the name of a video, extract the sound to a .wav file, and return the filename of the new file.
    ffmpeg_command should be the full path to ffmpeg (e.g., /usr/local/bin/ffmpeg)
    """

    # Generate a filename for the temporary audio file
    with NamedTemporaryFile(suffix='.wav') as tf:
        wave_filename = tf.name

    # Extract the sound from the video using ffmpeg
    subprocess.run([ffmpeg_command, '-i', video_filename, '-vn', wave_filename],
                   check=True, stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    return wave_filename





