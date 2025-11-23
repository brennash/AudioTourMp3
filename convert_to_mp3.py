#!/usr/bin/env python3
"""
Convert a transcript text file to MP3 using Google Text-to-Speech or Microsoft Edge TTS.

Usage:
    python convert_to_mp3.py <input_file.txt>
    
Example:
    python convert_to_mp3.py transcripts/kilkenny_castle.txt
    # Creates mp3/kilkenny_castle.mp3
"""

import argparse
import os
import asyncio
from pathlib import Path
from gtts import gTTS
import edge_tts


async def convert_with_edge_tts(text: str, output_file: str, voice: str = None, rate: str = "+0%"):
    """
    Convert text to speech using Microsoft Edge TTS.
    
    Args:
        text: Text to convert
        output_file: Path to output MP3 file
        voice: Voice name (e.g., "en-IE-ConnorNeural" for Irish, "en-GB-SoniaNeural" for British)
              If None, uses default voice
        rate: Speech rate adjustment (e.g., "+0%", "-20%", "+20%")
    
    Returns:
        Path to the created MP3 file
    """
    if voice is None:
        # Default to a good English voice
        voice = "en-US-AriaNeural"
    
    communicate = edge_tts.Communicate(text, voice, rate=rate)
    await communicate.save(output_file)
    return output_file


def convert_txt_to_mp3(
    input_file: str,
    output_dir: str = "mp3",
    engine: str = "google",
    slow: bool = False,
    lang: str = "en",
    tld: str = "com",
    voice: str = None,
    rate: str = "+0%"
):
    """
    Convert a text file to MP3 using Google Text-to-Speech or Microsoft Edge TTS.
    
    Args:
        input_file: Path to the input text file
        output_dir: Directory to save the output MP3 file (default: "mp3")
        engine: TTS engine to use - "google" or "edge" (default: "google")
        slow: If True, use slower speech speed (Google TTS only, default: False)
        lang: Language code for voice selection (Google TTS only, default: "en")
             Examples: "en" (English), "en-US", "en-GB", "en-AU", "es", "fr", etc.
        tld: Top-level domain for Google TTS service (Google TTS only, affects accent/voice)
             Examples: "com", "co.uk", "com.au", "ca" (default: "com")
        voice: Voice name for Edge TTS (Edge TTS only)
              Examples: "en-IE-ConnorNeural" (Irish), "en-GB-SoniaNeural" (British),
                       "en-US-AriaNeural" (US), "en-AU-NatashaNeural" (Australian)
        rate: Speech rate for Edge TTS (Edge TTS only, default: "+0%")
              Examples: "+0%", "-20%", "+20%", "-50%"
    
    Returns:
        Path to the created MP3 file
    """
    # Validate input file exists
    input_path = Path(input_file)
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_file}")
    
    if not input_path.is_file():
        raise ValueError(f"Input path is not a file: {input_file}")
    
    # Read the transcript
    try:
        with open(input_path, 'r', encoding='utf-8') as f:
            text = f.read().strip()
    except Exception as e:
        raise IOError(f"Error reading input file: {e}")
    
    if not text:
        raise ValueError(f"Input file is empty: {input_file}")
    
    # Create output directory if it doesn't exist
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Generate output filename (same name as input, but with .mp3 extension)
    output_filename = input_path.stem + ".mp3"
    output_file = output_path / output_filename
    
    # Convert text to speech
    print(f"Converting '{input_file}' to speech using {engine.upper()} TTS...")
    print(f"Text length: {len(text)} characters")
    
    try:
        if engine.lower() == "edge":
            # Use Microsoft Edge TTS
            if voice:
                print(f"Voice: {voice}, Rate: {rate}")
            else:
                print(f"Using default voice, Rate: {rate}")
            
            # Run async edge-tts function
            asyncio.run(convert_with_edge_tts(text, str(output_file), voice, rate))
            
        else:  # Default to Google TTS
            # Create gTTS object with specified parameters
            # Note: en-IE doesn't work well with gTTS, so we'll use en-GB with co.uk as fallback
            if lang == "en-IE":
                print("Warning: en-IE not well supported by Google TTS, using en-GB instead")
                lang = "en-GB"
                tld = "co.uk"
            
            print(f"Language: {lang}, Speed: {'slow' if slow else 'normal'}, TLD: {tld}")
            tts = gTTS(text=text, lang=lang, slow=slow, tld=tld)
            
            # Save to MP3 file
            print(f"Saving MP3 to: {output_file}")
            tts.save(str(output_file))
        
        print(f"✓ Successfully created: {output_file}")
        return str(output_file)
    
    except Exception as e:
        raise RuntimeError(f"Error during text-to-speech conversion: {e}")


def main():
    """Main entry point for the script."""
    parser = argparse.ArgumentParser(
        description="Convert a transcript text file to MP3 using Google Text-to-Speech or Microsoft Edge TTS",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Google TTS (default)
  python convert_to_mp3.py transcripts/kilkenny_castle.txt
  python convert_to_mp3.py input.txt --slow
  python convert_to_mp3.py input.txt --lang en-GB --tld co.uk
  
  # Edge TTS
  python convert_to_mp3.py input.txt --engine edge
  python convert_to_mp3.py input.txt --engine edge --voice en-IE-ConnorNeural
  python convert_to_mp3.py input.txt --engine edge --voice en-GB-SoniaNeural --rate -20%
        """
    )
    
    parser.add_argument(
        'input_file',
        type=str,
        help='Path to the input text file'
    )
    
    parser.add_argument(
        '--output-dir',
        type=str,
        default='mp3',
        help='Directory to save the output MP3 file (default: mp3)'
    )
    
    parser.add_argument(
        '--engine',
        type=str,
        choices=['google', 'edge'],
        default='google',
        help='TTS engine to use: google or edge (default: google)'
    )
    
    parser.add_argument(
        '--slow',
        action='store_true',
        help='Use slower speech speed (Google TTS only, default: normal speed)'
    )
    
    parser.add_argument(
        '--lang',
        type=str,
        default='en',
        help='Language code for voice selection (Google TTS only, default: en). '
             'Examples: en, en-US, en-GB, en-AU, es, fr, de, etc. '
             'Note: en-IE not well supported, use Edge TTS with --voice en-IE-ConnorNeural for Irish accent'
    )
    
    parser.add_argument(
        '--tld',
        type=str,
        default='com',
        help='Top-level domain for Google TTS service, affects accent/voice '
             '(Google TTS only, default: com). Examples: com, co.uk, com.au, ca'
    )
    
    parser.add_argument(
        '--voice',
        type=str,
        default=None,
        help='Voice name for Edge TTS (Edge TTS only). '
             'Examples: en-IE-ConnorNeural (Irish male), en-IE-EmilyNeural (Irish female), '
             'en-GB-SoniaNeural (British), en-US-AriaNeural (US), en-AU-NatashaNeural (Australian). '
             'Use "edge-tts --list-voices" to see all available voices'
    )
    
    parser.add_argument(
        '--rate',
        type=str,
        default='+0%',
        help='Speech rate for Edge TTS (Edge TTS only, default: +0%%). '
             'Examples: +0%%, -20%% (slower), +20%% (faster), -50%% (much slower)'
    )
    
    args = parser.parse_args()
    
    try:
        convert_txt_to_mp3(
            args.input_file,
            args.output_dir,
            engine=args.engine,
            slow=args.slow,
            lang=args.lang,
            tld=args.tld,
            voice=args.voice,
            rate=args.rate
        )
    except Exception as e:
        print(f"Error: {e}", file=os.sys.stderr)
        os.sys.exit(1)


if __name__ == "__main__":
    main()

