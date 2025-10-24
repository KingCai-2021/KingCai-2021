# Quick Start Guide

## For Windows Server

### Step 1: Install Python
Download and install Python 3.8+ from https://www.python.org/downloads/
- ✅ Check "Add Python to PATH" during installation

### Step 2: Install Dependencies
Double-click `setup_windows.bat` to automatically:
- Create virtual environment
- Install all dependencies

### Step 3: Start Server
Double-click `start_server.bat` to start the development server

### Step 4: Access Application
Open your browser and visit: http://localhost:5000

## For Production

### Option 1: Run with Waitress
1. Edit `start_server_production.bat` and change the SECRET_KEY
2. Run `start_server_production.bat`
3. Access at: http://localhost:8080

### Option 2: Configure as Windows Service
1. Download NSSM from https://nssm.cc/download
2. Run as Administrator:
```cmd
nssm install PDFToolbox
```
3. Configure:
   - Path: `C:\path\to\project\venv\Scripts\python.exe`
   - Arguments: `-c "from waitress import serve; from app import app; serve(app, host='0.0.0.0', port=8080)"`
4. Start service:
```cmd
nssm start PDFToolbox
```

## Features Available

- 📑 Merge PDFs
- ✂️ Split PDFs
- 🗜️ Compress PDFs
- 🔄 Rotate PDFs
- 📄 Extract Pages
- 🖼️ PDF to Images
- 📷 Images to PDF
- 💧 Add Watermark
- 🔒 Protect PDF
- 🔓 Unlock PDF

## Documentation

- `README.md` - Full English documentation
- `Windows部署指南.md` - Complete Chinese deployment guide

## Need Help?

Check the troubleshooting section in README.md or submit an issue on GitHub.
