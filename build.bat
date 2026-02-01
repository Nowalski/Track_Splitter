@echo off
echo 🎵 SL Track Splitter Pro - Build Script
echo =====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found! Please install Python first.
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python found
echo.

REM Run the build script
echo 🔨 Starting build process...
python build_exe.py

echo.
echo 🎉 Build process completed!
echo.
echo 📦 Check the following folders:
echo   • dist\ - Contains the single EXE file
echo   • SL_Track_Splitter_Pro_Portable\ - Portable package
echo.
pause
