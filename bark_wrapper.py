"""
Wrapper for Bark to fix PyTorch 2.6+ weights_only issue
"""
import sys
import torch

# Monkey patch torch.load to use weights_only=False
# This is safe for Bark models from the official repository
_original_torch_load = torch.load

def _patched_torch_load(*args, **kwargs):
    # Override weights_only to False for compatibility with Bark models
    kwargs['weights_only'] = False
    return _original_torch_load(*args, **kwargs)

torch.load = _patched_torch_load

# Now import and run bark
from bark import generate_audio, preload_models, SAMPLE_RATE
from scipy.io.wavfile import write as write_wav
import argparse

def main():
    parser = argparse.ArgumentParser(description='Generate audio with Bark')
    parser.add_argument('--text', type=str, required=True, help='Text to convert to speech')
    parser.add_argument('--output_filename', type=str, default='bark_out.wav', help='Output filename')
    parser.add_argument('--voice_preset', type=str, default='v2/en_speaker_6', help='Voice preset')

    args = parser.parse_args()

    print(f"Using GPU: {torch.cuda.get_device_name(0)}")

    # Generate audio
    audio_array = generate_audio(args.text, history_prompt=args.voice_preset)

    # Save to file
    write_wav(args.output_filename, SAMPLE_RATE, audio_array)
    print(f"Audio saved to {args.output_filename}")

if __name__ == "__main__":
    main()
