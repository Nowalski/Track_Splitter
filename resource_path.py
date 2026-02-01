
import sys
import os

def get_ffmpeg_path():
    """Get the correct path to FFmpeg executable"""
    if hasattr(sys, '_MEIPASS'):
        # Running from PyInstaller bundle
        bundle_dir = sys._MEIPASS
        ffmpeg_path = os.path.join(bundle_dir, "ffmpeg.exe")
        if os.path.exists(ffmpeg_path):
            return ffmpeg_path
    
    # Check current directory
    ffmpeg_path = os.path.join(os.getcwd(), "ffmpeg.exe")
    if os.path.exists(ffmpeg_path):
        return ffmpeg_path
    
    # Check system PATH
    try:
        subprocess.run(["ffmpeg", "-version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        return "ffmpeg"
    except:
        pass
    
    return None

def get_ffprobe_path():
    """Get the correct path to FFprobe executable"""
    if hasattr(sys, '_MEIPASS'):
        # Running from PyInstaller bundle
        bundle_dir = sys._MEIPASS
        ffprobe_path = os.path.join(bundle_dir, "ffprobe.exe")
        if os.path.exists(ffprobe_path):
            return ffprobe_path
    
    # Check current directory
    ffprobe_path = os.path.join(os.getcwd(), "ffprobe.exe")
    if os.path.exists(ffprobe_path):
        return ffprobe_path
    
    # Check system PATH
    try:
        subprocess.run(["ffprobe", "-version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        return "ffprobe"
    except:
        pass
    
    return None
