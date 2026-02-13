#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎬 Quran Reels Generator - Professional Edition
Backend Server with Video Processing Engine

Features:
- Flask REST API
- Video Generation with MoviePy
- Multiple Aspect Ratios (9:16, 16:9, 1:1)
- English Translations Support
- Google Drive Integration
- Smart Caching System
- Progress Tracking
- Batch Processing
- Error Handling & Retry Logic

Author: Arabian AI School
"""

import os
import sys
import json
import time
import random
import shutil
import logging
import hashlib
import base64
import requests
import threading
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# Flask imports
from flask import Flask, request, jsonify, send_file, send_from_directory
from flask_cors import CORS

# Environment variables
from dotenv import load_dotenv
load_dotenv()

# Video processing imports
from moviepy.editor import (
    VideoFileClip, AudioFileClip, TextClip, 
    CompositeVideoClip, concatenate_videoclips
)
import moviepy.video.fx.all as vfx
from pydub import AudioSegment
from PIL import Image, ImageDraw, ImageFont

# ==========================================
# 📁 DIRECTORY SETUP
# ==========================================

BASE_DIR = Path(__file__).parent.absolute()
BACKGROUNDS_DIR = BASE_DIR / "backgrounds"
FONTS_DIR = BASE_DIR / "fonts"
CACHE_DIR = BASE_DIR / "cache"
OUTPUTS_DIR = BASE_DIR / "outputs"
LOGS_DIR = BASE_DIR / "logs"

# Create directories
for directory in [BACKGROUNDS_DIR, FONTS_DIR, CACHE_DIR, OUTPUTS_DIR, LOGS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Cache subdirectories
(CACHE_DIR / "audio").mkdir(exist_ok=True)
(CACHE_DIR / "text_arabic").mkdir(exist_ok=True)
(CACHE_DIR / "text_english").mkdir(exist_ok=True)

# Output subdirectories
(OUTPUTS_DIR / "videos").mkdir(exist_ok=True)
(OUTPUTS_DIR / "temp").mkdir(exist_ok=True)

# ==========================================
# 📝 LOGGING SETUP
# ==========================================

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOGS_DIR / 'app.log', encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

# ==========================================
# 🎨 CONSTANTS & CONFIGURATIONS
# ==========================================

# Verse counts for each Surah
VERSE_COUNTS = {
    1: 7, 2: 286, 3: 200, 4: 176, 5: 120, 6: 165, 7: 206, 8: 75, 9: 129, 10: 109,
    11: 123, 12: 111, 13: 43, 14: 52, 15: 99, 16: 128, 17: 111, 18: 110, 19: 98, 20: 135,
    21: 112, 22: 78, 23: 118, 24: 64, 25: 77, 26: 227, 27: 93, 28: 88, 29: 69, 30: 60,
    31: 34, 32: 30, 33: 73, 34: 54, 35: 45, 36: 83, 37: 182, 38: 88, 39: 75, 40: 85,
    41: 54, 42: 53, 43: 89, 44: 59, 45: 37, 46: 35, 47: 38, 48: 29, 49: 18, 50: 45,
    51: 60, 52: 49, 53: 62, 54: 55, 55: 78, 56: 96, 57: 29, 58: 22, 59: 24, 60: 13,
    61: 14, 62: 11, 63: 11, 64: 18, 65: 12, 66: 12, 67: 30, 68: 52, 69: 52, 70: 44,
    71: 28, 72: 28, 73: 20, 74: 56, 75: 40, 76: 31, 77: 50, 78: 40, 79: 46, 80: 42,
    81: 29, 82: 19, 83: 36, 84: 25, 85: 22, 86: 17, 87: 19, 88: 26, 89: 30, 90: 20,
    91: 15, 92: 21, 93: 11, 94: 8, 95: 8, 96: 19, 97: 5, 98: 8, 99: 8, 100: 11,
    101: 11, 102: 8, 103: 3, 104: 9, 105: 5, 106: 4, 107: 7, 108: 3, 109: 6, 110: 3,
    111: 5, 112: 4, 113: 5, 114: 6
}

# Surah names in Arabic
SURAH_NAMES = [
    'الفاتحة', 'البقرة', 'آل عمران', 'النساء', 'المائدة', 'الأنعام', 'الأعراف', 'الأنفال', 
    'التوبة', 'يونس', 'هود', 'يوسف', 'الرعد', 'إبراهيم', 'الحجر', 'النحل', 'الإسراء', 'الكهف',
    'مريم', 'طه', 'الأنبياء', 'الحج', 'المؤمنون', 'النور', 'الفرقان', 'الشعراء', 'النمل', 'القصص',
    'العنكبوت', 'الروم', 'لقمان', 'السجدة', 'الأحزاب', 'سبأ', 'فاطر', 'يس', 'الصافات', 'ص',
    'الزمر', 'غافر', 'فصلت', 'الشورى', 'الزخرف', 'الدخان', 'الجاثية', 'الأحقاف', 'محمد', 'الفتح',
    'الحجرات', 'ق', 'الذاريات', 'الطور', 'النجم', 'القمر', 'الرحمن', 'الواقعة', 'الحديد', 'المجادلة',
    'الحشر', 'الممتحنة', 'الصف', 'الجمعة', 'المنافقون', 'التغابن', 'الطلاق', 'التحريم', 'الملك', 
    'القلم', 'الحاقة', 'المعارج', 'نوح', 'الجن', 'المزمل', 'المدثر', 'القيامة', 'الإنسان', 'المرسلات',
    'النبأ', 'النازعات', 'عبس', 'التكوير', 'الانفطار', 'المطففين', 'الانشقاق', 'البروج', 'الطارق',
    'الأعلى', 'الغاشية', 'الفجر', 'البلد', 'الشمس', 'الليل', 'الضحى', 'الشرح', 'التين', 'العلق',
    'القدر', 'البينة', 'الزلزلة', 'العاديات', 'القارعة', 'التكاثر', 'العصر', 'الهمزة', 'الفيل',
    'قريش', 'الماعون', 'الكوثر', 'الكافرون', 'النصر', 'المسد', 'الإخلاص', 'الفلق', 'الناس'
]

# Reciters mapping
RECITERS = {
    'AbdulBasit_Mujawwad': 'AbdulSamad_64kbps_QuranExplorer.Com',
    'AbdulBasit_Murattal': 'Abdul_Basit_Murattal_64kbps',
    'Sudais': 'Abdurrahmaan_As-Sudais_64kbps',
    'Maher': 'Maher_AlMuaiqly_64kbps',
    'Minshawy': 'Minshawy_Mujawwad_64kbps',
    'Shuraym': 'Saood_ash-Shuraym_64kbps',
    'Alafasy': 'Alafasy_64kbps',
    'Husary': 'Husary_64kbps',
    'Hudhaify': 'Hudhaify_64kbps',
    'Shaatree': 'Abu_Bakr_Ash-Shaatree_128kbps',
    'AlBanna': 'mahmoud_ali_al_banna_32kbps'
}

# Translation editions
TRANSLATIONS = {
    'sahih': 'en.sahih',
    'pickthall': 'en.pickthall',
    'khattab': 'en.khattab'
}

# Aspect ratios
ASPECT_RATIOS = {
    'reels': (1080, 1920),      # 9:16 - Instagram Reels, TikTok, YouTube Shorts
    'youtube': (1920, 1080),    # 16:9 - YouTube Standard
    'instagram': (1080, 1080)   # 1:1 - Instagram Post
}

# Video settings
VIDEO_FPS = 24
VIDEO_CODEC = 'libx264'
AUDIO_CODEC = 'aac'
AUDIO_BITRATE = '192k'

# ==========================================
# 🌍 GLOBAL STATE MANAGEMENT
# ==========================================

class ProgressTracker:
    """Thread-safe progress tracking"""
    
    def __init__(self):
        self._lock = threading.Lock()
        self.reset()
    
    def reset(self):
        with self._lock:
            self.percent = 0
            self.status = 'جاري التحضير...'
            self.logs = []
            self.is_running = False
            self.is_complete = False
            self.error = None
            self.output_path = None
            self.start_time = None
            self.estimated_time = None
    
    def update(self, percent: int, status: str):
        with self._lock:
            self.percent = percent
            self.status = status
            logger.info(f"Progress: {percent}% - {status}")
    
    def add_log(self, message: str, level: str = 'info'):
        with self._lock:
            self.logs.append({'message': message, 'level': level, 'time': datetime.now().isoformat()})
            logger.info(f"[{level.upper()}] {message}")
    
    def set_running(self, running: bool):
        with self._lock:
            self.is_running = running
            if running:
                self.start_time = time.time()
    
    def set_complete(self, output_path: str = None):
        with self._lock:
            self.is_complete = True
            self.is_running = False
            self.output_path = output_path
            self.percent = 100
    
    def set_error(self, error: str):
        with self._lock:
            self.error = error
            self.is_running = False
    
    def get_state(self) -> Dict:
        with self._lock:
            return {
                'percent': self.percent,
                'status': self.status,
                'logs': self.logs,
                'is_running': self.is_running,
                'is_complete': self.is_complete,
                'error': self.error,
                'output_path': self.output_path,
                'estimated_time': self.estimated_time
            }

progress = ProgressTracker()

# ==========================================
# 🎵 AUDIO PROCESSING
# ==========================================

def detect_silence(sound: AudioSegment, silence_thresh: int = -40, chunk_size: int = 10) -> Tuple[int, int]:
    """
    Detect leading and trailing silence in audio
    
    Args:
        sound: AudioSegment to analyze
        silence_thresh: dBFS threshold for silence
        chunk_size: Size of chunks to analyze (ms)
    
    Returns:
        Tuple of (leading_silence_ms, trailing_silence_ms)
    """
    def detect_leading(s):
        trim_ms = 0
        while trim_ms < len(s) and s[trim_ms:trim_ms + chunk_size].dBFS < silence_thresh:
            trim_ms += chunk_size
        return trim_ms
    
    leading = detect_leading(sound)
    trailing = detect_leading(sound.reverse())
    
    return leading, trailing

def download_audio(reciter_id: str, surah: int, ayah: int, use_cache: bool = True) -> str:
    """
    Download audio for a specific ayah with caching support
    
    Args:
        reciter_id: Reciter identifier
        surah: Surah number (1-114)
        ayah: Ayah number
        use_cache: Whether to use cached audio
    
    Returns:
        Path to the audio file
    """
    # Generate cache key
    cache_key = f"{reciter_id}_{surah:03d}_{ayah:03d}.mp3"
    cache_path = CACHE_DIR / "audio" / cache_key
    
    # Check cache
    if use_cache and cache_path.exists():
        logger.info(f"Using cached audio: {cache_key}")
        return str(cache_path)
    
    # Download from API
    filename = f'{surah:03d}{ayah:03d}.mp3'
    url = f'https://everyayah.com/data/{reciter_id}/{filename}'
    
    try:
        progress.add_log(f"تحميل صوت الآية {ayah} من السورة {surah}")
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        
        # Save to cache
        with open(cache_path, 'wb') as f:
            f.write(response.content)
        
        # Trim silence
        sound = AudioSegment.from_file(str(cache_path), 'mp3')
        leading, trailing = detect_silence(sound, sound.dBFS - 16)
        
        trimmed = sound[leading:len(sound) - trailing]
        trimmed.export(str(cache_path), format='mp3')
        
        logger.info(f"Downloaded and cached audio: {cache_key}")
        return str(cache_path)
        
    except Exception as e:
        logger.error(f"Failed to download audio: {e}")
        raise

# ==========================================
# 📖 TEXT PROCESSING
# ==========================================

def get_ayah_text(surah: int, ayah: int, edition: str = 'quran-uthmani', use_cache: bool = True) -> str:
    """
    Get ayah text (Arabic or translation) with caching
    
    Args:
        surah: Surah number
        ayah: Ayah number
        edition: Text edition (quran-uthmani or translation edition)
        use_cache: Whether to use cached text
    
    Returns:
        Ayah text
    """
    # Generate cache key
    cache_key = f"{surah:03d}_{ayah:03d}_{edition}.txt"
    
    # Determine cache directory
    if edition == 'quran-uthmani':
        cache_dir = CACHE_DIR / "text_arabic"
    else:
        cache_dir = CACHE_DIR / "text_english"
    
    cache_path = cache_dir / cache_key
    
    # Check cache
    if use_cache and cache_path.exists():
        with open(cache_path, 'r', encoding='utf-8') as f:
            return f.read()
    
    # Fetch from API
    try:
        url = f'https://api.alquran.cloud/v1/ayah/{surah}:{ayah}/{edition}'
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        
        data = response.json()
        text = data['data']['text']
        
        # Cache the text
        with open(cache_path, 'w', encoding='utf-8') as f:
            f.write(text)
        
        return text
        
    except Exception as e:
        logger.error(f"Failed to fetch ayah text: {e}")
        raise

def wrap_text(text: str, max_words_per_line: int) -> str:
    """
    Wrap text into multiple lines
    
    Args:
        text: Text to wrap
        max_words_per_line: Maximum words per line
    
    Returns:
        Wrapped text with newlines
    """
    words = text.split()
    lines = []
    
    for i in range(0, len(words), max_words_per_line):
        line = ' '.join(words[i:i + max_words_per_line])
        lines.append(line)
    
    return '\n'.join(lines)

# ==========================================
# 🎬 VIDEO PROCESSING
# ==========================================

def pick_background(category: str = 'random') -> str:
    """
    Pick a random background video
    
    Args:
        category: Background category (nature, mosques, patterns, random)
    
    Returns:
        Path to background video file
    """
    if category == 'random':
        categories = ['nature', 'mosques', 'patterns']
        category = random.choice([c for c in categories if (BACKGROUNDS_DIR / c).exists()])
    
    bg_dir = BACKGROUNDS_DIR / category
    
    if not bg_dir.exists():
        logger.warning(f"Background directory not found: {bg_dir}, using default")
        bg_dir = BACKGROUNDS_DIR
    
    # Get all video files
    video_files = list(bg_dir.glob('*.mp4')) + list(bg_dir.glob('*.mov'))
    
    if not video_files:
        raise FileNotFoundError(f"No background videos found in {bg_dir}")
    
    return str(random.choice(video_files))

def create_text_overlay(
    arabic_text: str,
    english_text: str,
    duration: float,
    size: Tuple[int, int],
    with_translation: bool = True,
    arabic_font: str = None,
    english_font: str = None
) -> CompositeVideoClip:
    """
    Create text overlay with Arabic and optional English translation
    
    Args:
        arabic_text: Arabic text
        english_text: English translation
        duration: Duration in seconds
        size: Video size (width, height)
        with_translation: Whether to include English translation
        arabic_font: Path to Arabic font
        english_font: Path to English font
    
    Returns:
        CompositeVideoClip with text layers
    """
    width, height = size
    
    # Default fonts
    if arabic_font is None:
        arabic_font = str(FONTS_DIR / "Amiri-Bold.ttf")
    if english_font is None:
        english_font = str(FONTS_DIR / "Cairo-Regular.ttf")
    
    # Calculate font sizes based on aspect ratio
    if height > width:  # Portrait (9:16)
        arabic_fontsize = 45
        english_fontsize = 28
        arabic_words_per_line = 6
        english_words_per_line = 8
    elif height < width:  # Landscape (16:9)
        arabic_fontsize = 55
        english_fontsize = 32
        arabic_words_per_line = 10
        english_words_per_line = 12
    else:  # Square (1:1)
        arabic_fontsize = 48
        english_fontsize = 30
        arabic_words_per_line = 7
        english_words_per_line = 9
    
    # Adjust font size based on text length
    arabic_words = len(arabic_text.split())
    if arabic_words > 40:
        arabic_fontsize = int(arabic_fontsize * 0.8)
        arabic_words_per_line = int(arabic_words_per_line * 1.3)
    elif arabic_words > 25:
        arabic_fontsize = int(arabic_fontsize * 0.9)
        arabic_words_per_line = int(arabic_words_per_line * 1.15)
    
    # Wrap text
    wrapped_arabic = wrap_text(arabic_text, arabic_words_per_line)
    
    # Create Arabic text clip
    arabic_clip = TextClip(
        wrapped_arabic,
        font=arabic_font,
        fontsize=arabic_fontsize,
        color='white',
        stroke_color='#d4af37',  # Gold border
        stroke_width=2,
        method='caption',
        size=(int(width * 0.9), None),
        align='center'
    ).set_duration(duration)
    
    # Add fade effects
    arabic_clip = arabic_clip.crossfadein(0.3).crossfadeout(0.3)
    
    # Position Arabic text
    if with_translation:
        # Center slightly above middle
        arabic_clip = arabic_clip.set_position(('center', int(height * 0.35)))
    else:
        # Center
        arabic_clip = arabic_clip.set_position('center')
    
    clips = [arabic_clip]
    
    # Add English translation if requested
    if with_translation and english_text:
        wrapped_english = wrap_text(english_text, english_words_per_line)
        
        english_clip = TextClip(
            wrapped_english,
            font=english_font,
            fontsize=english_fontsize,
            color='white',
            stroke_color='black',
            stroke_width=1,
            method='caption',
            size=(int(width * 0.85), None),
            align='center'
        ).set_duration(duration)
        
        # Add fade effects
        english_clip = english_clip.crossfadein(0.3).crossfadeout(0.3)
        
        # Position below Arabic
        english_clip = english_clip.set_position(('center', int(height * 0.58)))
        
        clips.append(english_clip)
    
    return clips

def add_watermark(
    size: Tuple[int, int],
    duration: float,
    watermark_text: str = "@QuranReels",
    position: str = 'bottom-right'
) -> TextClip:
    """
    Create watermark text clip
    
    Args:
        size: Video size (width, height)
        duration: Duration in seconds
        watermark_text: Watermark text
        position: Position (bottom-right, bottom-left, top-right, top-left)
    
    Returns:
        TextClip for watermark
    """
    width, height = size
    
    # Create watermark
    watermark = TextClip(
        watermark_text,
        font=str(FONTS_DIR / "Cairo-Regular.ttf"),
        fontsize=24,
        color='white',
        stroke_color='black',
        stroke_width=1
    ).set_duration(duration).set_opacity(0.7)
    
    # Position
    margin = 20
    if position == 'bottom-right':
        pos = (width - watermark.w - margin, height - watermark.h - margin)
    elif position == 'bottom-left':
        pos = (margin, height - watermark.h - margin)
    elif position == 'top-right':
        pos = (width - watermark.w - margin, margin)
    else:  # top-left
        pos = (margin, margin)
    
    watermark = watermark.set_position(pos)
    
    return watermark

def create_video_segment(
    audio_path: str,
    arabic_text: str,
    english_text: str,
    background_path: str,
    aspect_ratio: str = 'reels',
    with_translation: bool = True,
    watermark_text: str = "@QuranReels",
    watermark_position: str = 'bottom-right'
) -> VideoFileClip:
    """
    Create a single video segment for one ayah
    
    Args:
        audio_path: Path to audio file
        arabic_text: Arabic text
        english_text: English translation
        background_path: Path to background video
        aspect_ratio: Aspect ratio key (reels, youtube, instagram)
        with_translation: Whether to include translation
        watermark_text: Watermark text
        watermark_position: Watermark position
    
    Returns:
        Composed video clip
    """
    # Get video dimensions
    size = ASPECT_RATIOS[aspect_ratio]
    
    # Load audio
    audio = AudioFileClip(audio_path)
    duration = audio.duration
    
    # Add audio fade effects
    audio = audio.audio_fadein(0.2).audio_fadeout(0.2)
    
    # Load and prepare background
    background = VideoFileClip(background_path)
    
    # Resize background to fit aspect ratio
    bg_width, bg_height = size
    background = background.resize(height=bg_height) if background.h < bg_height else background.resize(width=bg_width)
    
    # Crop to exact size
    background = background.crop(
        x_center=background.w / 2,
        y_center=background.h / 2,
        width=bg_width,
        height=bg_height
    )
    
    # Loop background to match audio duration
    if background.duration < duration:
        background = background.loop(duration=duration)
    else:
        background = background.subclip(0, duration)
    
    # Create text overlays
    text_clips = create_text_overlay(
        arabic_text,
        english_text,
        duration,
        size,
        with_translation
    )
    
    # Create watermark
    watermark = add_watermark(size, duration, watermark_text, watermark_position)
    
    # Compose all layers
    final_clips = [background] + text_clips + [watermark]
    video = CompositeVideoClip(final_clips, size=size)
    
    # Set audio
    video = video.set_audio(audio)
    
    return video

# ==========================================
# 🚀 MAIN VIDEO GENERATION
# ==========================================

def generate_video(
    reciter: str,
    surah: int,
    start_ayah: int,
    end_ayah: int,
    aspect_ratio: str = 'reels',
    translation: str = 'sahih',
    with_translation: bool = True,
    background_category: str = 'random',
    watermark_text: str = "@QuranReels"
) -> str:
    """
    Generate Quran video with multiple ayahs
    
    Args:
        reciter: Reciter key
        surah: Surah number (1-114)
        start_ayah: Starting ayah number
        end_ayah: Ending ayah number
        aspect_ratio: Aspect ratio (reels, youtube, instagram)
        translation: Translation edition (sahih, pickthall, khattab)
        with_translation: Whether to include English translation
        background_category: Background category
        watermark_text: Watermark text
    
    Returns:
        Path to generated video file
    """
    try:
        progress.set_running(True)
        progress.update(0, 'بدء إنشاء الفيديو...')
        progress.add_log(f"إنشاء فيديو: سورة {SURAH_NAMES[surah-1]}, آيات {start_ayah}-{end_ayah}")
        
        # Validate inputs
        max_ayah = VERSE_COUNTS[surah]
        end_ayah = min(end_ayah, max_ayah)
        
        if end_ayah < start_ayah:
            raise ValueError("آية النهاية يجب أن تكون بعد آية البداية")
        
        total_ayahs = end_ayah - start_ayah + 1
        progress.add_log(f"عدد الآيات: {total_ayahs}")
        
        # Get reciter ID
        reciter_id = RECITERS.get(reciter, list(RECITERS.values())[0])
        
        # Get translation edition
        translation_edition = TRANSLATIONS.get(translation, TRANSLATIONS['sahih'])
        
        # Create video segments
        segments = []
        
        for idx, ayah in enumerate(range(start_ayah, end_ayah + 1), 1):
            progress_percent = int(10 + (idx / total_ayahs) * 70)
            progress.update(progress_percent, f'معالجة الآية {ayah} من {total_ayahs}')
            
            # Download audio
            progress.add_log(f"[{idx}/{total_ayahs}] تحميل صوت الآية {ayah}")
            audio_path = download_audio(reciter_id, surah, ayah)
            
            # Get Arabic text
            progress.add_log(f"[{idx}/{total_ayahs}] جلب النص العربي")
            arabic_text = get_ayah_text(surah, ayah, 'quran-uthmani')
            
            # Get English translation
            english_text = ""
            if with_translation:
                progress.add_log(f"[{idx}/{total_ayahs}] جلب الترجمة الإنجليزية")
                english_text = get_ayah_text(surah, ayah, translation_edition)
            
            # Pick background
            background_path = pick_background(background_category)
            
            # Create segment
            progress.add_log(f"[{idx}/{total_ayahs}] إنشاء مقطع الفيديو")
            segment = create_video_segment(
                audio_path,
                arabic_text,
                english_text,
                background_path,
                aspect_ratio,
                with_translation,
                watermark_text
            )
            
            segments.append(segment)
        
        # Concatenate all segments
        progress.update(85, 'دمج المقاطع...')
        progress.add_log("دمج جميع مقاطع الفيديو")
        
        final_video = concatenate_videoclips(segments, method='compose')
        
        # Generate output filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        surah_name = SURAH_NAMES[surah - 1]
        output_filename = f"Quran_{surah_name}_{start_ayah}-{end_ayah}_{aspect_ratio}_{timestamp}.mp4"
        output_path = OUTPUTS_DIR / "videos" / output_filename
        
        # Write video file
        progress.update(90, 'كتابة ملف الفيديو...')
        progress.add_log(f"حفظ الفيديو: {output_filename}")
        
        final_video.write_videofile(
            str(output_path),
            fps=VIDEO_FPS,
            codec=VIDEO_CODEC,
            audio_codec=AUDIO_CODEC,
            audio_bitrate=AUDIO_BITRATE,
            preset='medium',
            threads=4,
            logger=None  # Suppress moviepy progress bar
        )
        
        # Close clips
        for segment in segments:
            segment.close()
        final_video.close()
        
        progress.update(95, 'رفع إلى Google Drive...')
        
        # Upload to Google Drive
        drive_url = upload_to_google_drive(str(output_path), surah_name)
        
        if drive_url:
            progress.add_log(f"تم الرفع إلى Google Drive: {drive_url}", 'success')
        
        progress.set_complete(str(output_path))
        progress.add_log("تم إنشاء الفيديو بنجاح! ✨", 'success')
        
        return str(output_path)
        
    except Exception as e:
        error_msg = f"خطأ في إنشاء الفيديو: {str(e)}"
        logger.error(error_msg, exc_info=True)
        progress.set_error(error_msg)
        progress.add_log(error_msg, 'error')
        raise

# ==========================================
# ☁️ GOOGLE DRIVE INTEGRATION
# ==========================================

def upload_to_google_drive(video_path: str, surah_name: str) -> Optional[str]:
    """
    Upload video to Google Drive using Apps Script Web App
    
    Args:
        video_path: Path to video file
        surah_name: Surah name for folder organization
    
    Returns:
        Google Drive file URL or None if failed
    """
    apps_script_url = os.getenv('GOOGLE_APPS_SCRIPT_URL')
    drive_folder_name = os.getenv('GOOGLE_DRIVE_FOLDER', 'quran')
    payload_encoding = os.getenv('GOOGLE_APPS_SCRIPT_ENCODING', 'base64').lower()
    
    if not apps_script_url:
        logger.warning("Google Apps Script URL not configured, upload skipped")
        return None

    if payload_encoding not in {'base64', 'hex'}:
        logger.warning("Unsupported GOOGLE_APPS_SCRIPT_ENCODING, fallback to base64")
        payload_encoding = 'base64'
    
    try:
        progress.add_log("رفع الفيديو إلى Google Drive...")
        
        # Read video file
        with open(video_path, 'rb') as f:
            video_data = f.read()
        
        # Prepare payload
        filename = os.path.basename(video_path)
        
        if payload_encoding == 'hex':
            encoded_video_data = video_data.hex()
        else:
            encoded_video_data = base64.b64encode(video_data).decode('utf-8')

        payload = {
            'filename': filename,
            'folder': drive_folder_name,
            'surah': surah_name,
            'encoding': payload_encoding,
            'mimeType': 'video/mp4',
            'data': encoded_video_data
        }
        
        # Send POST request
        response = requests.post(
            apps_script_url,
            json=payload,
            timeout=300  # 5 minutes timeout for large files
        )
        
        response.raise_for_status()

        try:
            result = response.json()
        except ValueError:
            logger.error(f"Apps Script returned non-JSON response: {response.text[:500]}")
            return None
        
        if result.get('success'):
            drive_url = result.get('url')
            logger.info(f"Uploaded to Google Drive: {drive_url}")
            return drive_url
        else:
            logger.error(f"Drive upload failed: {result.get('error')}")
            return None
            
    except Exception as e:
        logger.error(f"Failed to upload to Google Drive: {e}")
        return None

# ==========================================
# 🌐 FLASK APPLICATION
# ==========================================

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    """Serve the main HTML page"""
    index_path = BASE_DIR / 'index.html'
    if index_path.exists():
        return send_file(str(index_path))
    else:
        return jsonify({'error': 'index.html not found'}), 404

@app.route('/api/config', methods=['GET'])
def get_config():
    """Get application configuration"""
    return jsonify({
        'surahs': SURAH_NAMES,
        'verse_counts': VERSE_COUNTS,
        'reciters': list(RECITERS.keys()),
        'translations': list(TRANSLATIONS.keys()),
        'aspect_ratios': list(ASPECT_RATIOS.keys()),
        'background_categories': ['nature', 'mosques', 'patterns', 'random']
    })

@app.route('/api/generate', methods=['POST'])
def api_generate_video():
    """Start video generation"""
    if progress.is_running:
        return jsonify({'error': 'عملية إنشاء فيديو قيد التنفيذ بالفعل'}), 400
    
    data = request.json
    
    # Extract parameters
    reciter = data.get('reciter', 'AbdulBasit_Mujawwad')
    surah = int(data.get('surah', 1))
    start_ayah = int(data.get('start_ayah', 1))
    end_ayah = int(data.get('end_ayah', 7))
    aspect_ratio = data.get('aspect_ratio', 'reels')
    translation = data.get('translation', 'sahih')
    with_translation = data.get('with_translation', True)
    background_category = data.get('background_category', 'random')
    watermark_text = data.get('watermark_text', '@QuranReels')
    
    # Reset progress
    progress.reset()
    
    # Start generation in background thread
    thread = threading.Thread(
        target=generate_video,
        args=(reciter, surah, start_ayah, end_ayah, aspect_ratio, translation, 
              with_translation, background_category, watermark_text),
        daemon=True
    )
    thread.start()
    
    return jsonify({'success': True, 'message': 'بدأ إنشاء الفيديو'})

@app.route('/api/progress', methods=['GET'])
def get_progress():
    """Get current progress status"""
    return jsonify(progress.get_state())

@app.route('/api/download/<path:filename>', methods=['GET'])
def download_video(filename):
    """Download generated video"""
    file_path = OUTPUTS_DIR / "videos" / filename
    if file_path.exists():
        return send_file(str(file_path), as_attachment=True)
    else:
        return jsonify({'error': 'File not found'}), 404

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get usage statistics"""
    videos_dir = OUTPUTS_DIR / "videos"
    video_files = list(videos_dir.glob('*.mp4'))
    
    total_videos = len(video_files)
    total_size = sum(f.stat().st_size for f in video_files)
    total_size_mb = total_size / (1024 * 1024)
    
    # Get cache stats
    cache_audio = list((CACHE_DIR / "audio").glob('*.mp3'))
    cache_size = sum(f.stat().st_size for f in cache_audio)
    cache_size_mb = cache_size / (1024 * 1024)
    
    return jsonify({
        'total_videos': total_videos,
        'total_size_mb': round(total_size_mb, 2),
        'cached_audios': len(cache_audio),
        'cache_size_mb': round(cache_size_mb, 2),
        'last_video': video_files[-1].name if video_files else None
    })

@app.route('/api/apps-script-template', methods=['GET'])
def apps_script_template():
    """Return a lightweight Google Apps Script template (no OAuth flow required)."""
    script = """function doPost(e) {
  try {
    var data = JSON.parse(e.postData.contents || '{}');
    var folderName = data.folder || 'quran';
    var filename = data.filename || ('quran_' + Date.now() + '.mp4');
    var mimeType = data.mimeType || 'video/mp4';
    var encoding = (data.encoding || 'base64').toLowerCase();
    var binary;

    if (encoding === 'hex') {
      binary = Utilities.newBlob(hexToBytes_(data.data), mimeType, filename);
    } else {
      binary = Utilities.newBlob(Utilities.base64Decode(data.data), mimeType, filename);
    }

    var folder = getOrCreateFolder_(folderName);
    var file = folder.createFile(binary);

    return ContentService
      .createTextOutput(JSON.stringify({ success: true, url: file.getUrl(), fileId: file.getId() }))
      .setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService
      .createTextOutput(JSON.stringify({ success: false, error: String(err) }))
      .setMimeType(ContentService.MimeType.JSON);
  }
}

function getOrCreateFolder_(name) {
  var folders = DriveApp.getFoldersByName(name);
  return folders.hasNext() ? folders.next() : DriveApp.createFolder(name);
}

function hexToBytes_(hex) {
  var bytes = [];
  for (var i = 0; i < hex.length; i += 2) bytes.push(parseInt(hex.substr(i, 2), 16));
  return bytes;
}
"""
    return jsonify({
        'success': True,
        'notes': 'Deploy as Web App (Execute as Me, Anyone with link). No OAuth client setup required.',
        'env': {
            'GOOGLE_APPS_SCRIPT_URL': 'https://script.google.com/macros/s/.../exec',
            'GOOGLE_DRIVE_FOLDER': 'quran',
            'GOOGLE_APPS_SCRIPT_ENCODING': 'base64'
        },
        'script': script
    })

@app.route('/api/clear-cache', methods=['POST'])
def clear_cache():
    """Clear cache directory"""
    try:
        for cache_subdir in ['audio', 'text_arabic', 'text_english']:
            cache_path = CACHE_DIR / cache_subdir
            if cache_path.exists():
                shutil.rmtree(cache_path)
                cache_path.mkdir()
        
        return jsonify({'success': True, 'message': 'تم مسح الذاكرة المؤقتة'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==========================================
# 🚀 MAIN ENTRY POINT
# ==========================================

def main():
    """Main entry point"""
    logger.info("=" * 50)
    logger.info("🎬 Quran Reels Generator - Professional Edition")
    logger.info("=" * 50)
    logger.info(f"📁 Base Directory: {BASE_DIR}")
    logger.info(f"🎨 Backgrounds: {BACKGROUNDS_DIR}")
    logger.info(f"✍️  Fonts: {FONTS_DIR}")
    logger.info(f"💾 Cache: {CACHE_DIR}")
    logger.info(f"📹 Outputs: {OUTPUTS_DIR}")
    logger.info("=" * 50)
    
    # Check required directories
    if not (BACKGROUNDS_DIR / "nature").exists():
        logger.warning("⚠️  Background videos not found! Please download backgrounds.")
    
    if not list(FONTS_DIR.glob('*.ttf')):
        logger.warning("⚠️  Fonts not found! Please download fonts.")
    
    # Start Flask server
    logger.info("🚀 Starting Flask server...")
    logger.info("🌐 Open: http://localhost:5000")
    logger.info("=" * 50)
    
    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)

if __name__ == '__main__':
    main()
