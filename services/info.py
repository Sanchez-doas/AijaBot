import asyncio

from yt_dlp import YoutubeDL

from config import ALLOWER_VIDEO_FORMATS

ydl_opts = {
    'noplaylist':True,
    'quiet':True,
    'no_warnings':True,
    'js_runtime': { 'node':{} }
}

def get_info(url: str) -> dict | None:
    try:
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
    except Exception as e:
        return
        print('An error occured: ' + e)

    data = {
        'title': info['title'],
        'uploader': info['uploader'],
        'formats': {
        fmt['height']: fmt['format_id']
        for fmt in info['formats']
        if fmt.get('height') in ALLOWER_VIDEO_FORMATS 
        }
    }

    for thumbnail in reversed(info.get('thumbnails',[])):
        url = thumbnail.get('url','')
        if url.endswith(('.jpg', '.jpeg', '.png')):
            data['thumbnail'] = url
            break
    
    minutes = info['duration'] // 60
    seconds = info['duration'] % 60
    data['duration'] = f"{minutes:02d}:{seconds:02d}"


    return data