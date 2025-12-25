import asyncio
from dataclasses import dataclass
from pathlib import Path

from yt_dlp import YoutubeDL

from config import settings

ydl_opts = {
    'noplaylist':True,
    'quiet':True,
    'no_warnings':True,
    'js_runtime': { 'node':{} },
    'merge_output_format':'mp4',
    'outtmpl': f"{settings.DOWNLOAD_DIR}/%(title)s.%(ext)s"
}


def download(url: str, file_format: str) -> Path:
    opts = ydl_opts.copy()

    if file_format == 'audio':
        opts['format'] = 'bestaudio[acodec=opus]/bestaudio'
    else:
        opts['format'] = f"{file_format}+bestaudio"

    with YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=True)
        file_path = Path(info['requested_downloads'][0]['filepath'])


    return file_path