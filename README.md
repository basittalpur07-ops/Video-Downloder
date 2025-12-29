# 🎥 Multi-Platform Video Downloader

A professional, production-ready Streamlit web application for downloading videos from multiple platforms including YouTube, Instagram, Facebook, TikTok, and more.

## 📋 Features

- **Multi-Platform Support**: Download videos from YouTube, Instagram, Facebook, Twitter/X, TikTok, Vimeo, Dailymotion, Reddit, Twitch, and more
- **Multiple Format Options**: 
  - Best quality (video + audio combined)
  - Audio-only downloads (MP3 format)
  - Custom format selection with various resolutions
- **User-Friendly Interface**: Clean, intuitive Streamlit-based UI
- **Video Information Display**: Shows title, uploader, duration, and thumbnail before downloading
- **Error Handling**: Graceful error handling with clear user messages
- **Download Progress**: Real-time feedback during download process
- **Format Information**: Displays available formats with file sizes

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Step-by-Step Setup

1. **Clone or download this repository**
```bash
git clone <repository-url>
cd video-downloader
```

2. **Create a virtual environment (recommended)**
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Optional: Install FFmpeg (for audio conversion)**

FFmpeg is required for audio extraction and format conversion:

- **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH
- **macOS**: `brew install ffmpeg`
- **Linux**: `sudo apt-get install ffmpeg`

## 🎯 How to Run

1. **Activate your virtual environment** (if not already activated)
```bash
# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

2. **Run the Streamlit application**
```bash
streamlit run app.py
```

3. **Open your browser**

The application will automatically open in your default browser at `http://localhost:8501`

## 📖 Usage Guide

1. **Enter Video URL**: Paste the URL of the video you want to download
2. **Fetch Information**: Click "Fetch Video Info" to retrieve video details
3. **Select Download Type**:
   - **Best Quality**: Downloads highest quality video with audio
   - **Audio Only**: Extracts audio as MP3
   - **Custom Format**: Choose specific resolution and format
4. **Download**: Click "Download Video" and wait for processing
5. **Save File**: Use the "Save File" button to download to your computer

## 🌐 Supported Platforms

- ✅ YouTube
- ✅ Instagram
- ✅ Facebook
- ✅ Twitter/X
- ✅ TikTok
- ✅ Vimeo
- ✅ Dailymotion
- ✅ Reddit
- ✅ Twitch
- ✅ Many more (over 1000+ sites supported by yt-dlp)

## ⚠️ Limitations

- **Private Content**: Cannot download private or age-restricted videos without authentication
- **DRM-Protected Content**: Cannot download DRM-protected or encrypted streams
- **Platform Restrictions**: Some platforms may block or rate-limit download attempts
- **File Size**: Very large files may take time to process
- **Live Streams**: Limited support for live streaming content

## 🔧 Troubleshooting

### Common Issues

**Problem**: "Unable to extract video data"
- **Solution**: Check if the URL is correct and the video is publicly accessible

**Problem**: "Audio extraction failed"
- **Solution**: Ensure FFmpeg is installed and added to system PATH

**Problem**: "Download failed"
- **Solution**: Try a different format or check your internet connection

**Problem**: Application won't start
- **Solution**: Ensure all dependencies are installed: `pip install -r requirements.txt`

### Getting Help

If you encounter issues:
1. Check that yt-dlp is up to date: `pip install --upgrade yt-dlp`
2. Verify FFmpeg installation: `ffmpeg -version`
3. Check Streamlit version: `streamlit --version`

## 📚 Technical Details

### Architecture

- **Frontend**: Streamlit (Python-based web framework)
- **Video Extraction**: yt-dlp (robust video download library)
- **Audio Processing**: FFmpeg (optional, for format conversion)

### Code Structure
```
video-downloader/
│
├── app.py                 # Main application file
├── requirements.txt       # Python dependencies
└── README.md             # Documentation
```

### Key Components

- **VideoDownloader Class**: Handles all download logic
- **URL Validation**: Ensures proper URL format
- **Format Extraction**: Retrieves available video/audio formats
- **Progress Tracking**: Real-time download progress updates
- **Error Handling**: Comprehensive error management

## ⚖️ Legal and Ethical Usage

### Important Disclaimers

**This tool is intended for educational and personal use only.**

⚠️ **You must:**
- Only download content you have permission to download
- Respect copyright laws and intellectual property rights
- Comply with platform terms of service
- Use downloaded content legally and ethically

⚠️ **Do not:**
- Download copyrighted content without permission
- Redistribute downloaded content commercially
- Violate platform terms of service
- Use for piracy or unauthorized distribution

### Liability

The developers of this tool are not responsible for misuse. Users are solely responsible for ensuring their use complies with applicable laws and regulations.

## 🔄 Updates and Maintenance

To keep the application working optimally:
```bash
# Update yt-dlp (recommended regularly)
pip install --upgrade yt-dlp

# Update all dependencies
pip install --upgrade -r requirements.txt
```

## 🤝 Contributing

Contributions are welcome! Please ensure:
- Code follows PEP 8 style guidelines
- All features are tested
- Documentation is updated
- Legal and ethical guidelines are maintained

## 📄 License

This project is provided as-is for educational purposes. Users are responsible for compliance with all applicable laws and platform terms of service.

## 🔗 Resources

- [yt-dlp Documentation](https://github.com/yt-dlp/yt-dlp)
- [Streamlit Documentation](https://docs.streamlit.io)
- [FFmpeg Documentation](https://ffmpeg.org/documentation.html)

## 📞 Support

For issues, questions, or suggestions:
- Open an issue in the repository
- Check existing documentation
- Review troubleshooting section

---

**Remember**: Always respect content creators and platform policies. Download responsibly! 🎯