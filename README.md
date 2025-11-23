# AudioTourMp3

A Python tool for converting transcript text files into MP3 audio files using text-to-speech technology. Perfect for creating audio tours, narration, and spoken content from written transcripts.

## How It Works

The script reads a text file containing your transcript, processes it through a text-to-speech (TTS) engine, and generates an MP3 audio file. The system supports two TTS engines:

1. **Google Text-to-Speech (gTTS)**: A simple, free service that converts text to speech using Google's TTS API. Requires an internet connection.

2. **Microsoft Edge TTS**: A high-quality neural TTS service that provides natural-sounding voices with extensive customization options. Also free and requires an internet connection.

The workflow is straightforward:
- Input: A `.txt` file containing your transcript
- Processing: The text is sent to the selected TTS engine
- Output: An MP3 file saved in the specified output directory (default: `mp3/`)

The output filename matches the input filename (e.g., `kilkenny_castle.txt` → `kilkenny_castle.mp3`).

## Installation

Install the required dependencies:

```
gtts==2.5.1
edge-tts==6.1.9
```



```bash
pip install -r requirements.txt
```

This will install:
- `gtts` (Google Text-to-Speech)
- `edge-tts` (Microsoft Edge TTS)

## Usage

### Basic Syntax

```bash
python convert_to_mp3.py <input_file.txt> [options]
```

### Quick Start

```bash
# Convert a transcript using default settings (Google TTS)
python convert_to_mp3.py transcripts/kilkenny_castle.txt
```

This creates `mp3/kilkenny_castle.mp3` with default settings.

## Command-Line Options

### Required Arguments

- **`input_file`**: Path to the input text file (positional argument)
  - Example: `transcripts/kilkenny_castle.txt`

### Common Options

| Option | Description | Default | Example |
|--------|-------------|---------|---------|
| `--output-dir` | Directory to save the output MP3 file | `mp3` | `--output-dir audio` |
| `--engine` | TTS engine to use: `google` or `edge` | `google` | `--engine edge` |

### Google TTS Options

These options only apply when using `--engine google` (or when no engine is specified, as Google is the default):

| Option | Description | Default | Example |
|--------|-------------|---------|---------|
| `--slow` | Use slower speech speed (flag, no value needed) | Normal speed | `--slow` |
| `--lang` | Language code for voice selection | `en` | `--lang en-GB` |
| `--tld` | Top-level domain for Google TTS service (affects accent/voice) | `com` | `--tld co.uk` |

**Language codes (`--lang`)**: `en`, `en-US`, `en-GB`, `en-AU`, `es`, `fr`, `de`, `it`, `pt`, `ja`, `ko`, `zh`, etc.

**Note**: `en-IE` (Irish) is not well supported by Google TTS. For Irish accents, use Edge TTS with `--voice en-IE-ConnorNeural` or `--voice en-IE-EmilyNeural`.

**TLD examples (`--tld`)**: `com` (US), `co.uk` (UK), `com.au` (Australia), `ca` (Canada), `ie` (Ireland - limited support)

### Edge TTS Options

These options only apply when using `--engine edge`:

| Option | Description | Default | Example |
|--------|-------------|---------|---------|
| `--voice` | Specific voice name for Edge TTS | `en-US-AriaNeural` | `--voice en-IE-ConnorNeural` |
| `--rate` | Speech rate adjustment (percentage) | `+0%` | `--rate -20%` |

**Voice naming format**: `{language}-{region}-{name}Neural`

**Popular voice examples**:
- Irish: `en-IE-ConnorNeural` (male), `en-IE-EmilyNeural` (female)
- British: `en-GB-SoniaNeural` (female), `en-GB-RyanNeural` (male)
- US: `en-US-AriaNeural` (female), `en-US-DavisNeural` (male)
- Australian: `en-AU-NatashaNeural` (female), `en-AU-WilliamNeural` (male)

**Rate values (`--rate`)**: 
- `+0%` = normal speed
- `-20%` = 20% slower
- `+20%` = 20% faster
- `-50%` = 50% slower (much slower)
- Range: typically `-50%` to `+100%`

**Finding available voices**:
```bash
# List all available Edge TTS voices
edge-tts --list-voices

# Filter for specific language/region
edge-tts --list-voices | grep "en-IE"  # Irish voices
edge-tts --list-voices | grep "en-GB"  # British voices
```

## Examples

### Google TTS Examples

```bash
# Basic usage with default settings
python convert_to_mp3.py transcripts/kilkenny_castle.txt

# Slower speech for better clarity
python convert_to_mp3.py transcripts/kilkenny_castle.txt --slow

# British English accent
python convert_to_mp3.py transcripts/kilkenny_castle.txt --lang en-GB --tld co.uk

# Australian English accent
python convert_to_mp3.py transcripts/kilkenny_castle.txt --lang en-AU --tld com.au

# Spanish language
python convert_to_mp3.py transcripts/spanish_tour.txt --lang es

# Custom output directory
python convert_to_mp3.py transcripts/kilkenny_castle.txt --output-dir audio

# Combine multiple options
python convert_to_mp3.py transcripts/kilkenny_castle.txt --lang en-GB --tld co.uk --slow --output-dir audio
```

### Edge TTS Examples

```bash
# Basic Edge TTS usage (uses default US voice)
python convert_to_mp3.py transcripts/kilkenny_castle.txt --engine edge

# Irish accent (male voice)
python convert_to_mp3.py transcripts/kilkenny_castle.txt --engine edge --voice en-IE-ConnorNeural

# Irish accent (female voice)
python convert_to_mp3.py transcripts/kilkenny_castle.txt --engine edge --voice en-IE-EmilyNeural

# British accent with slower speech
python convert_to_mp3.py transcripts/kilkenny_castle.txt --engine edge --voice en-GB-SoniaNeural --rate -20%

# US accent with faster speech
python convert_to_mp3.py transcripts/kilkenny_castle.txt --engine edge --voice en-US-AriaNeural --rate +20%

# Australian accent
python convert_to_mp3.py transcripts/kilkenny_castle.txt --engine edge --voice en-AU-NatashaNeural

# Combine with custom output directory
python convert_to_mp3.py transcripts/kilkenny_castle.txt --engine edge --voice en-IE-ConnorNeural --rate -10% --output-dir audio
```

## Output

The script creates MP3 files in the specified output directory (default: `mp3/`). The output filename is derived from the input filename:

- Input: `transcripts/kilkenny_castle.txt`
- Output: `mp3/kilkenny_castle.mp3`

If the output directory doesn't exist, it will be created automatically.

## Requirements

- Python 3.6 or higher
- Internet connection (both TTS engines require online access)
- Dependencies listed in `requirements.txt`

## Troubleshooting

### Irish Accent Not Working with Google TTS

Google TTS has limited support for Irish English (`en-IE`). If you specify `--lang en-IE` with Google TTS, the script will automatically fall back to British English (`en-GB`). 

**Solution**: Use Edge TTS for Irish accents:
```bash
python convert_to_mp3.py input.txt --engine edge --voice en-IE-ConnorNeural
```

### Finding the Right Voice

Use the Edge TTS CLI to explore available voices:
```bash
edge-tts --list-voices
```

Filter by language or region:
```bash
edge-tts --list-voices | grep "en-IE"  # Irish
edge-tts --list-voices | grep "en-GB"  # British
```

### Network Issues

Both TTS engines require an internet connection. If you encounter connection errors:
- Check your internet connection
- Verify firewall settings aren't blocking the TTS services
- Try again after a few moments (services may be temporarily unavailable)

## License

See LICENSE file for details.
