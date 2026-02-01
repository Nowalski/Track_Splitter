@echo off
echo 🎵 Quick Build for SL Track Splitter Pro
echo ========================================

echo 📦 Installing PyInstaller...
python -m pip install pyinstaller pillow

echo 🎨 Creating icon...
python -c "
try:
    from PIL import Image, ImageDraw
    img = Image.new('RGBA', (256, 256), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.ellipse([10, 10, 246, 246], fill=(0, 212, 255, 255))
    draw.rectangle([125, 50, 131, 150], fill=(255, 255, 255, 255))
    draw.ellipse([110, 140, 146, 180], fill=(255, 255, 255, 255))
    img.save('icon.ico', 'ICO', sizes=[(256,256)])
    print('✅ Icon created')
except:
    print('⚠️ Icon failed, continuing anyway')
"

echo 🔨 Building executable...
python -m PyInstaller --onefile --windowed --name="SL Track Splitter Pro" --add-data="ffmpeg.exe;." --add-data="ffprobe.exe;." --clean --noconfirm gui_app.py

echo.
echo ✅ Build completed!
echo 📦 Check the "dist" folder for your executable
pause
