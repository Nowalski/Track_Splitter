"""
Build script for SL Track Splitter Pro
Creates a single executable with all dependencies included
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def create_icon():
    """Create application icon"""
    try:
        import tkinter as tk
        from PIL import Image, ImageDraw
        
        size = 256
        img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # Background circle
        draw.ellipse([20, 20, size-20, size-20], fill=(0, 212, 255, 255), outline=(0, 180, 230, 255), width=8)
        
        # Music notes
        draw.rectangle([size//2-4, 60, size//2+4, 160], fill=(26, 26, 26, 255))
        draw.ellipse([size//2-20, 150, size//2+20, 190], fill=(26, 26, 26, 255))
        draw.rectangle([size//2+40, 80, size//2+44, 140], fill=(26, 26, 26, 255))
        draw.ellipse([size//2+24, 130, size//2+64, 170], fill=(26, 26, 26, 255))
        
        # Split lines
        for i in range(3):
            y = 200 + i * 15
            draw.line([40, y, size-40, y], fill=(139, 92, 246, 255), width=4)
        
        img.save('icon.ico', format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)])
        print("✅ Icon created successfully!")
        return True
    except ImportError:
        print("⚠️ PIL not found, creating placeholder icon...")
        # Create simple placeholder
        with open('icon.ico', 'wb') as f:
            f.write(b'')
        return False

def install_requirements():
    """Install required packages"""
    print("📦 Installing required packages...")
    packages = [
        'pyinstaller',
        'pillow'
    ]
    
    for package in packages:
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])
            print(f"✅ {package} installed")
        except subprocess.CalledProcessError:
            print(f"❌ Failed to install {package}")
            return False
    return True

def build_executable():
    """Build the executable using PyInstaller"""
    print("🔨 Building executable...")
    
    # Try to find pyinstaller
    pyinstaller_cmd = None
    try:
        # Try as module
        subprocess.check_call([sys.executable, '-m', 'PyInstaller', '--version'], 
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        pyinstaller_cmd = [sys.executable, '-m', 'PyInstaller']
    except (subprocess.CalledProcessError, FileNotFoundError):
        try:
            # Try as direct command
            subprocess.check_call(['pyinstaller', '--version'], 
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            pyinstaller_cmd = ['pyinstaller']
        except (subprocess.CalledProcessError, FileNotFoundError):
            print("❌ PyInstaller not found. Please install it with: pip install pyinstaller")
            return False
    
    # PyInstaller command
    cmd = pyinstaller_cmd + [
        '--onefile',                    # Create single EXE
        '--windowed',                   # No console window
        '--icon=icon.ico',              # Application icon
        '--name=SL Track Splitter Pro', # EXE name
        '--add-data=ffmpeg.exe;.',      # Include ffmpeg
        '--add-data=ffprobe.exe;.',     # Include ffprobe
        '--hidden-import=tkinter',      # Ensure tkinter is included
        '--hidden-import=PIL',          # Ensure PIL is included
        '--clean',                      # Clean temporary files
        '--noconfirm',                  # Overwrite existing files
        'gui_app.py'                    # Main script
    ]
    
    try:
        print(f"Running: {' '.join(cmd)}")
        subprocess.check_call(cmd)
        print("✅ Build completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed: {e}")
        return False

def create_portable_package():
    """Create a portable package with all files"""
    print("📁 Creating portable package...")
    
    # Create dist directory
    dist_dir = Path("SL_Track_Splitter_Pro_Portable")
    if dist_dir.exists():
        shutil.rmtree(dist_dir)
    dist_dir.mkdir()
    
    # Copy executable
    exe_source = Path("dist/SL Track Splitter Pro.exe")
    if exe_source.exists():
        shutil.copy2(exe_source, dist_dir / "SL Track Splitter Pro.exe")
        print("✅ Executable copied")
    
    # Copy FFmpeg files
    for file in ["ffmpeg.exe", "ffprobe.exe"]:
        if Path(file).exists():
            shutil.copy2(file, dist_dir / file)
            print(f"✅ {file} copied")
    
    # Create README for portable version
    readme_content = """# SL Track Splitter Pro - Portable Version

## Installation
No installation required! Just run `SL Track Splitter Pro.exe`

## Features
- Modern dark theme interface
- Dual Second Life presets (4.99s & 9.99s)
- Support for multiple audio formats
- Real-time progress tracking
- Professional audio processing

## Created by
salty.spicy (salty_a) in Second Life
Discord: salty_a

## Requirements
- Windows 10 or later
- No additional dependencies required
"""
    
    with open(dist_dir / "README.txt", "w") as f:
        f.write(readme_content)
    
    print("✅ Portable package created!")
    return True

def main():
    """Main build process"""
    print("🎵 SL Track Splitter Pro - Build Script")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not Path("gui_app.py").exists():
        print("❌ gui_app.py not found. Please run this script from the project directory.")
        return
    
    # Step 1: Create icon
    print("\n🎨 Creating application icon...")
    create_icon()
    
    # Step 2: Install requirements
    print("\n📦 Installing requirements...")
    if not install_requirements():
        print("❌ Failed to install requirements")
        return
    
    # Step 3: Build executable
    print("\n🔨 Building executable...")
    if not build_executable():
        print("❌ Build failed")
        return
    
    # Step 4: Create portable package
    print("\n📁 Creating portable package...")
    if not create_portable_package():
        print("❌ Failed to create portable package")
        return
    
    print("\n🎉 Build completed successfully!")
    print("=" * 50)
    print("📦 Output files:")
    print("  • dist/SL Track Splitter Pro.exe - Single executable")
    print("  • SL_Track_Splitter_Pro_Portable/ - Portable package")
    print("\n🚀 Ready for distribution on GitHub!")

if __name__ == "__main__":
    main()
