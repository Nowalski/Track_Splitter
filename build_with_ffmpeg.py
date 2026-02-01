"""
Build script that properly bundles FFmpeg with the executable
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def create_resource_file():
    """Create a resource file to handle FFmpeg paths"""
    resource_code = '''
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
'''
    
    with open('resource_path.py', 'w') as f:
        f.write(resource_code)
    print("✅ Resource path file created")

def build_executable():
    """Build the executable with proper FFmpeg bundling"""
    print("🔨 Building executable with FFmpeg...")
    
    # Create resource file
    create_resource_file()
    
    # Build command
    cmd = [
        sys.executable, '-m', 'PyInstaller',
        '--onefile',
        '--windowed',
        '--name=SL_Track_Splitter_Pro',
        '--add-data=ffmpeg.exe;.',
        '--add-data=ffprobe.exe;.',
        '--add-data=resource_path.py;.',
        '--hidden-import=resource_path',
        '--hidden-import=subprocess',
        '--hidden-import=os',
        '--hidden-import=sys',
        '--clean',
        '--noconfirm',
        'gui_app.py'
    ]
    
    # Add icon if it exists
    if Path("icon.ico").exists():
        cmd.insert(-1, '--icon=icon.ico')
    
    try:
        print(f"Running: {' '.join(cmd)}")
        subprocess.check_call(cmd)
        print("✅ Build completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed: {e}")
        return False

def create_installer_package():
    """Create a complete package with installer"""
    print("📦 Creating installer package...")
    
    # Create installer directory
    installer_dir = Path("SL_Track_Splitter_Pro_Installer")
    if installer_dir.exists():
        shutil.rmtree(installer_dir)
    installer_dir.mkdir()
    
    # Copy executable
    exe_path = Path("dist/SL_Track_Splitter_Pro.exe")
    if exe_path.exists():
        shutil.copy2(exe_path, installer_dir / "SL Track Splitter Pro.exe")
    
    # Copy FFmpeg files as backup
    for file in ["ffmpeg.exe", "ffprobe.exe"]:
        if Path(file).exists():
            shutil.copy2(file, installer_dir / file)
    
    # Create setup instructions
    instructions = """# SL Track Splitter Pro - Setup Instructions

## Easy Installation
1. Run "SL Track Splitter Pro.exe"
2. No installation required!

## If FFmpeg Error Occurs
1. Copy "ffmpeg.exe" and "ffprobe.exe" to the same folder as the EXE
2. Run the application again

## Features
- Modern dark theme interface
- Dual Second Life presets (4.99s & 9.99s)
- Support for multiple audio formats
- Real-time progress tracking

## Created by
salty.spicy (salty_a) in Second Life
Discord: salty_a
"""
    
    with open(installer_dir / "README.txt", "w") as f:
        f.write(instructions)
    
    print("✅ Installer package created!")
    return True

def main():
    print("🎵 SL Track Splitter Pro - FFmpeg Build")
    print("=" * 50)
    
    # Check required files
    if not Path("gui_app.py").exists():
        print("❌ gui_app.py not found!")
        return
    
    if not Path("ffmpeg.exe").exists():
        print("❌ ffmpeg.exe not found! Please download FFmpeg first.")
        return
    
    # Build executable
    if not build_executable():
        return
    
    # Create installer package
    create_installer_package()
    
    print("\n🎉 Build completed successfully!")
    print("=" * 50)
    print("📦 Output files:")
    print("  • dist/SL_Track_Splitter_Pro.exe - Main executable")
    print("  • SL_Track_Splitter_Pro_Installer/ - Complete package")
    print("\n🚀 Ready for distribution!")

if __name__ == "__main__":
    main()
