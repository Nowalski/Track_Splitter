"""
Create a portable package with all files included
"""

import os
import shutil
from pathlib import Path

def create_portable_package():
    """Create a portable package with all necessary files"""
    print("🎵 Creating SL Track Splitter Pro Portable Package")
    print("=" * 55)
    
    # Create portable directory
    portable_dir = Path("SL_Track_Splitter_Pro_Portable_v2_1")
    if portable_dir.exists():
        shutil.rmtree(portable_dir)
    portable_dir.mkdir()
    
    # Copy the existing executable
    exe_source = Path("dist/SL_Track_Splitter_Pro.exe")
    if exe_source.exists():
        shutil.copy2(exe_source, portable_dir / "SL Track Splitter Pro.exe")
        print("✅ Executable copied")
    else:
        print("❌ Executable not found! Run build first.")
        return False
    
    # Copy FFmpeg files
    ffmpeg_files = ["ffmpeg.exe", "ffprobe.exe"]
    for file in ffmpeg_files:
        if Path(file).exists():
            shutil.copy2(file, portable_dir / file)
            print(f"✅ {file} copied")
        else:
            print(f"⚠️ {file} not found")
    
    # Copy launcher script
    launcher_content = '''@echo off
title SL Track Splitter Pro - Starting...
echo SL Track Splitter Pro
echo =====================
echo.
echo Checking for FFmpeg...
if not exist "ffmpeg.exe" (
    echo ERROR: FFmpeg not found!
    echo Please ensure all files are in the same folder.
    pause
    exit
)
if not exist "ffprobe.exe" (
    echo ERROR: FFprobe not found!
    echo Please ensure all files are in the same folder.
    pause
    exit
)
echo SUCCESS: FFmpeg found!
echo.
echo Starting SL Track Splitter Pro...
echo.
"SL Track Splitter Pro.exe"
if errorlevel 1 (
    echo.
    echo ERROR: Application encountered an error
    pause
)
'''
    
    with open(portable_dir / "Start SL Track Splitter Pro.bat", "w", encoding='utf-8') as f:
        f.write(launcher_content)
    print("✅ Launcher created")
    
    # Create comprehensive README
    readme_content = '''# 🎵 SL Track Splitter Pro - Portable Version

## 🚀 Quick Start

### Option 1: Use the Launcher (Recommended)
1. Double-click "Start SL Track Splitter Pro.bat"
2. The launcher will check for all required files
3. Application will start automatically

### Option 2: Run Directly
1. Double-click "SL Track Splitter Pro.exe"
2. Make sure ffmpeg.exe and ffprobe.exe are in the same folder

## 📁 Files Included
- `SL Track Splitter Pro.exe` - Main application
- `ffmpeg.exe` - Audio processing engine
- `ffprobe.exe` - Audio analysis tool
- `Start SL Track Splitter Pro.bat` - Safe launcher
- `README.txt` - This file

## ✨ Features
- 🎨 Ultra-modern dark theme interface
- ⚡ Real-time progress tracking
- 🎮 Dual Second Life presets (4.99s & 9.99s)
- 📊 Color-coded activity log
- 🎵 Support for multiple audio formats
- 📱 Responsive design for all screen sizes

## 🎮 Second Life Presets
- **SL 4.99s**: Standard preset for regular uploads
- **SL 9.99s**: Maximum duration for longer chunks
- Both optimized for SL (44.1kHz, Mono, 16-bit WAV)

## 📖 Usage Guide
1. **Select Files**: Click "Select Audio Files" or drag & drop
2. **Configure**: Use presets or adjust settings manually
3. **Process**: Click "🚀 Process Files" to split tracks
4. **Access**: Click "📂 Open Output" to get your files

## 🛠️ Troubleshooting

### "FFmpeg not found" Error
- Ensure all files are in the same folder
- Use the launcher script (recommended)
- Don't rename any files

### Application Won't Start
- Run as Administrator
- Check Windows Defender isn't blocking it
- Ensure you have Windows 10 or later

### No Output Files
- Check you have write permissions
- Ensure input audio files are valid
- Check the activity log for errors

## 👨‍💻 Creator
**salty.spicy (salty_a)**
- 🎮 Second Life: salty.spicy
- 💬 Discord: salty_a
- 📧 Created with ❤️ for the SL community

## 📄 License
Open source under MIT License

---
**Perfect for Second Life content creators!** 🎵
'''
    
    with open(portable_dir / "README.txt", "w", encoding='utf-8') as f:
        f.write(readme_content)
    print("✅ README created")
    
    # Create version info
    version_info = f'''SL Track Splitter Pro v2.0
Created by: salty.spicy (salty_a)
Build Date: {os.path.getmtime(__file__)}
Platform: Windows
Architecture: 64-bit

This is a portable version - no installation required!
'''
    
    with open(portable_dir / "VERSION.txt", "w", encoding='utf-8') as f:
        f.write(version_info)
    print("✅ Version info created")
    
    print(f"\n🎉 Portable package created successfully!")
    print(f"📁 Location: {portable_dir.absolute()}")
    print(f"📦 Size: {sum(f.stat().st_size for f in portable_dir.rglob('*') if f.is_file()) / (1024*1024):.1f} MB")
    print("\n🚀 Ready for distribution!")
    
    return True

if __name__ == "__main__":
    create_portable_package()
