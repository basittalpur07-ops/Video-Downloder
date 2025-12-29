"""
Multi-Platform Video Downloader
A professional Streamlit application for downloading videos from various platforms.
"""

import streamlit as st
import yt_dlp
import os
import tempfile
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import hashlib
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Video Downloader",
    page_icon="🎥",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better UI
st.markdown("""
    <style>
    .main-header {
        text-align: center;
        padding: 1rem 0;
        color: #1f77b4;
    }
    .stButton>button {
        width: 100%;
        background-color: #1f77b4;
        color: white;
        border-radius: 5px;
        padding: 0.5rem 1rem;
        font-weight: bold;
    }
    .success-box {
        padding: 1rem;
        border-radius: 5px;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
    }
    .error-box {
        padding: 1rem;
        border-radius: 5px;
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
    }
    .info-box {
        padding: 1rem;
        border-radius: 5px;
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        color: #0c5460;
    }
    </style>
""", unsafe_allow_html=True)


class VideoDownloader:
    """Main class for handling video downloads across multiple platforms."""
    
    SUPPORTED_PLATFORMS = [
        "YouTube", "Instagram", "Facebook", "Twitter/X", "TikTok",
        "Vimeo", "Dailymotion", "Reddit", "Twitch"
    ]
    
    def __init__(self):
        self.temp_dir = tempfile.gettempdir()
        
    def validate_url(self, url: str) -> Tuple[bool, str]:
        """
        Validate if the provided URL is properly formatted.
        
        Args:
            url: The URL to validate
            
        Returns:
            Tuple of (is_valid, message)
        """
        if not url or not url.strip():
            return False, "Please enter a URL"
        
        url = url.strip()
        url_pattern = re.compile(
            r'^https?://'
            r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'
            r'localhost|'
            r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'
            r'(?::\d+)?'
            r'(?:/?|[/?]\S+)$', re.IGNORECASE
        )
        
        if not url_pattern.match(url):
            return False, "Invalid URL format. Please enter a valid URL starting with http:// or https://"
        
        return True, "URL is valid"
    
    def get_video_info(self, url: str) -> Optional[Dict]:
        """
        Fetch video information without downloading.
        
        Args:
            url: Video URL
            
        Returns:
            Dictionary containing video information or None if failed
        """
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': False,
        }
        
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                return info
        except yt_dlp.utils.DownloadError as e:
            st.error(f"Error fetching video info: {str(e)}")
            return None
        except Exception as e:
            st.error(f"Unexpected error: {str(e)}")
            return None
    
    def get_available_formats(self, info: Dict) -> List[Dict]:
        """
        Extract and organize available download formats.
        
        Args:
            info: Video information dictionary
            
        Returns:
            List of format dictionaries
        """
        if not info or 'formats' not in info:
            return []
        
        formats = []
        seen_combinations = set()
        
        for fmt in info['formats']:
            # Skip formats without proper identifiers
            if not fmt.get('format_id'):
                continue
            
            resolution = fmt.get('resolution', 'audio only' if fmt.get('acodec') != 'none' else 'unknown')
            ext = fmt.get('ext', 'unknown')
            filesize = fmt.get('filesize') or fmt.get('filesize_approx', 0)
            
            # Create unique identifier for this format combination
            combination = f"{resolution}_{ext}"
            
            if combination not in seen_combinations:
                formats.append({
                    'format_id': fmt['format_id'],
                    'ext': ext,
                    'resolution': resolution,
                    'filesize': filesize,
                    'format_note': fmt.get('format_note', ''),
                    'vcodec': fmt.get('vcodec', 'none'),
                    'acodec': fmt.get('acodec', 'none')
                })
                seen_combinations.add(combination)
        
        return formats
    
    def format_filesize(self, size: int) -> str:
        """Convert bytes to human-readable format."""
        if size == 0:
            return "Unknown size"
        
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024.0:
                return f"{size:.1f} {unit}"
            size /= 1024.0
        return f"{size:.1f} TB"
    
    def download_video(self, url: str, format_id: str, download_type: str) -> Optional[str]:
        """
        Download video with specified format.
        
        Args:
            url: Video URL
            format_id: Selected format ID
            download_type: Type of download (video, audio, best)
            
        Returns:
            Path to downloaded file or None if failed
        """
        # Generate unique filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        hash_suffix = hashlib.md5(url.encode()).hexdigest()[:8]
        
        output_template = os.path.join(
            self.temp_dir, 
            f"video_{timestamp}_{hash_suffix}.%(ext)s"
        )
        
        ydl_opts = {
            'outtmpl': output_template,
            'quiet': False,
            'no_warnings': False,
            'progress_hooks': [self._progress_hook],
        }
        
        # Configure download options based on type
        if download_type == "audio":
            ydl_opts.update({
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
            })
        elif download_type == "best":
            ydl_opts['format'] = 'bestvideo+bestaudio/best'
        else:
            ydl_opts['format'] = format_id
        
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                
                # Find the downloaded file
                base_path = output_template.replace('.%(ext)s', '')
                for ext in ['mp4', 'webm', 'mkv', 'mp3', 'flv', 'm4a']:
                    potential_file = f"{base_path}.{ext}"
                    if os.path.exists(potential_file):
                        return potential_file
                
                return None
                
        except yt_dlp.utils.DownloadError as e:
            st.error(f"Download error: {str(e)}")
            return None
        except Exception as e:
            st.error(f"Unexpected error during download: {str(e)}")
            return None
    
    def _progress_hook(self, d):
        """Hook for download progress updates."""
        if d['status'] == 'downloading':
            if 'total_bytes' in d:
                percent = (d['downloaded_bytes'] / d['total_bytes']) * 100
                st.session_state.download_progress = percent
            elif 'downloaded_bytes' in d:
                # Show downloaded amount if total is unknown
                downloaded = self.format_filesize(d['downloaded_bytes'])
                st.session_state.download_status = f"Downloaded: {downloaded}"


def main():
    """Main application function."""
    
    # Initialize session state
    if 'video_info' not in st.session_state:
        st.session_state.video_info = None
    if 'download_progress' not in st.session_state:
        st.session_state.download_progress = 0
    if 'download_status' not in st.session_state:
        st.session_state.download_status = ""
    
    # Header
    st.markdown('<h1 class="main-header">🎥 Multi-Platform Video Downloader</h1>', 
                unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Initialize downloader
    downloader = VideoDownloader()
    
    # Supported platforms info
    with st.expander("ℹ️ Supported Platforms & Information"):
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**Supported Platforms:**")
            for platform in downloader.SUPPORTED_PLATFORMS[:5]:
                st.markdown(f"✓ {platform}")
        with col2:
            st.markdown("**Additional Platforms:**")
            for platform in downloader.SUPPORTED_PLATFORMS[5:]:
                st.markdown(f"✓ {platform}")
        
        st.markdown("---")
        st.markdown("""
        **Important Notes:**
        - Only public videos can be downloaded
        - Some platforms may have restrictions
        - Respect copyright and terms of service
        - For personal and educational use only
        """)
    
    st.markdown("---")
    
    # URL Input
    st.markdown("### 📎 Enter Video URL")
    url = st.text_input(
        "Paste the video URL here:",
        placeholder="https://www.youtube.com/watch?v=...",
        label_visibility="collapsed"
    )
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        fetch_button = st.button("🔍 Fetch Video Info", use_container_width=True)
    
    with col2:
        if st.button("🗑️ Clear", use_container_width=True):
            st.session_state.video_info = None
            st.rerun()
    
    # Fetch video information
    if fetch_button and url:
        is_valid, message = downloader.validate_url(url)
        
        if not is_valid:
            st.error(f"❌ {message}")
        else:
            with st.spinner("Fetching video information..."):
                info = downloader.get_video_info(url)
                
                if info:
                    st.session_state.video_info = info
                    st.success("✅ Video information fetched successfully!")
                else:
                    st.error("❌ Failed to fetch video information. Please check the URL and try again.")
    
    # Display video information and download options
    if st.session_state.video_info:
        info = st.session_state.video_info
        
        st.markdown("---")
        st.markdown("### 📹 Video Information")
        
        # Video details
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown(f"**Title:** {info.get('title', 'Unknown')}")
            st.markdown(f"**Uploader:** {info.get('uploader', 'Unknown')}")
            
            duration = info.get('duration', 0)
            if duration:
                minutes, seconds = divmod(duration, 60)
                st.markdown(f"**Duration:** {int(minutes)}m {int(seconds)}s")
        
        with col2:
            # Thumbnail
            thumbnail = info.get('thumbnail')
            if thumbnail:
                st.image(thumbnail, use_container_width=True)
        
        st.markdown("---")
        st.markdown("### ⬇️ Download Options")
        
        # Download type selection
        download_type = st.radio(
            "Select download type:",
            ["Best Quality (Video + Audio)", "Audio Only", "Custom Format"],
            horizontal=True
        )
        
        format_id = None
        
        if download_type == "Custom Format":
            formats = downloader.get_available_formats(info)
            
            if formats:
                # Filter video formats
                video_formats = [f for f in formats if f['vcodec'] != 'none']
                
                if video_formats:
                    format_options = []
                    for fmt in video_formats:
                        size_str = downloader.format_filesize(fmt['filesize'])
                        label = f"{fmt['resolution']} - {fmt['ext'].upper()} ({size_str})"
                        format_options.append(label)
                    
                    selected_format = st.selectbox(
                        "Choose format:",
                        format_options
                    )
                    
                    # Get the format_id for selected format
                    selected_index = format_options.index(selected_format)
                    format_id = video_formats[selected_index]['format_id']
                else:
                    st.warning("No video formats available for this content.")
            else:
                st.warning("Unable to retrieve format information.")
        
        # Download button
        st.markdown("---")
        
        if st.button("📥 Download Video", use_container_width=True, type="primary"):
            with st.spinner("Downloading... Please wait."):
                
                # Determine download parameters
                if download_type == "Best Quality (Video + Audio)":
                    download_mode = "best"
                    format_id = None
                elif download_type == "Audio Only":
                    download_mode = "audio"
                    format_id = None
                else:
                    download_mode = "video"
                
                # Download the file
                file_path = downloader.download_video(url, format_id, download_mode)
                
                if file_path and os.path.exists(file_path):
                    st.success("✅ Download completed successfully!")
                    
                    # Read file for download
                    with open(file_path, 'rb') as file:
                        file_data = file.read()
                    
                    # Get filename
                    filename = os.path.basename(file_path)
                    
                    # Download button
                    st.download_button(
                        label="💾 Save File",
                        data=file_data,
                        file_name=filename,
                        mime="application/octet-stream",
                        use_container_width=True
                    )
                    
                    # Clean up
                    try:
                        os.remove(file_path)
                    except:
                        pass
                else:
                    st.error("❌ Download failed. Please try again or select a different format.")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; font-size: 0.9em;'>
        <p>⚠️ <strong>Legal Disclaimer:</strong> This tool is for educational and personal use only.</p>
        <p>Please respect copyright laws and platform terms of service.</p>
        <p>Only download content you have permission to download.</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
