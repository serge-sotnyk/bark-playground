# Bark Playground

Text-to-speech playground using [Bark](https://github.com/suno-ai/bark) with CUDA support.

## Setup

This project uses [uv](https://github.com/astral-sh/uv) for dependency management.

```bash
# Install dependencies (automatically creates venv and installs PyTorch with CUDA)
uv sync
```

## Configuration

The project is configured to use PyTorch with CUDA 12.4 support on Windows. The configuration in `pyproject.toml` automatically:
- Installs PyTorch from the CUDA-enabled index
- Uses GPU acceleration when available
- Falls back to CPU on non-Windows platforms

## Usage

Generate speech from text:

```bash
uv run python bark_wrapper.py --text "Hello, my name is Suno." --output_filename "example.wav"
```

### Options

- `--text`: Text to convert to speech (required)
- `--output_filename`: Output WAV filename (default: `bark_out.wav`)
- `--voice_preset`: Voice preset to use (default: `v2/en_speaker_6`)

## Why bark_wrapper.py?

The wrapper script (`bark_wrapper.py`) is needed to work around a compatibility issue with PyTorch 2.6+, which changed the default value of `weights_only` parameter in `torch.load` from `False` to `True`. Bark models require `weights_only=False` to load correctly.

## GPU Support

The project automatically uses CUDA GPU acceleration if available. You can verify GPU usage:

```bash
uv run python -c "import torch; print(f'CUDA available: {torch.cuda.is_available()}'); print(f'GPU: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else \"N/A\"}')"
```

## Requirements

- Python 3.13+
- NVIDIA GPU with CUDA support (optional, falls back to CPU)
- CUDA 12.4+ drivers
