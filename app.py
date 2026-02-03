"""
Spectra - Audio Source Separation using Demucs
A Streamlit web application for separating audio into individual components
"""
import streamlit as st
import os
import time
from pathlib import Path

# Import local modules
import config
from utils import (
    sanitize_filename,
    validate_file_size,
    run_demucs,
    create_zip,
    cleanup_files,
    get_audio_duration
)

# Page configuration
st.set_page_config(
    page_title="Spectra - Audio Source Separation",
    page_icon="🎵",
    layout="wide"
)

# Session state initialization
if 'processing_complete' not in st.session_state:
    st.session_state.processing_complete = False
if 'output_dirs' not in st.session_state:
    st.session_state.output_dirs = []


def display_header():
    """Display app header and description"""
    st.title('🎵 Spectra')
    st.markdown("""
    **Separate audio into individual components** using state-of-the-art Demucs models.
    Upload your audio files and extract vocals, drums, bass, and other instruments.
    """)
    
    with st.expander("ℹ️ How to use"):
        st.markdown("""
        1. **Upload** your audio files (MP3 or WAV format)
        2. **Select** a Demucs model and configure options
        3. **Click** 'Separate Audio' to start processing
        4. **Download** the separated tracks as individual files or a ZIP archive
        
        **Tips:**
        - Higher quality models take longer but produce better results
        - The shift trick can improve quality but increases processing time
        - You can process multiple files at once (batch processing)
        """)


def validate_uploads(uploaded_files):
    """
    Validate uploaded files
    
    Returns:
        tuple: (is_valid, error_message)
    """
    if not uploaded_files:
        return False, "Please upload at least one audio file."
    
    if len(uploaded_files) > config.MAX_FILES_PER_BATCH:
        return False, f"Maximum {config.MAX_FILES_PER_BATCH} files allowed per batch."
    
    for uploaded_file in uploaded_files:
        # Validate file size
        file_size = uploaded_file.size
        if not validate_file_size(file_size, config.MAX_FILE_SIZE_MB):
            return False, f"File '{uploaded_file.name}' exceeds {config.MAX_FILE_SIZE_MB}MB limit."
        
        # Validate extension
        file_ext = uploaded_file.name.split('.')[-1].lower()
        if file_ext not in config.ALLOWED_EXTENSIONS:
            return False, f"File '{uploaded_file.name}' has unsupported format. Use {', '.join(config.ALLOWED_EXTENSIONS)}."
    
    return True, None


def process_audio_files(uploaded_files, selected_model, audio_format, shift_trick, overlap):
    """
    Process uploaded audio files with Demucs
    
    Returns:
        list: Output directories for successful separations
    """
    output_dirs = []
    temp_files = []
    
    # Create progress containers
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    total_files = len(uploaded_files)
    
    for idx, uploaded_file in enumerate(uploaded_files):
        try:
            # Update progress
            progress = (idx) / total_files
            progress_bar.progress(progress)
            status_text.info(f"Processing {idx + 1}/{total_files}: {uploaded_file.name}")
            
            # Sanitize filename and save temporarily
            safe_filename = sanitize_filename(uploaded_file.name)
            audio_file_path = os.path.join(config.UPLOAD_DIR, safe_filename)
            temp_files.append(audio_file_path)
            
            with open(audio_file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            # Get duration if possible (optional, for user info)
            duration = get_audio_duration(audio_file_path)
            if duration:
                st.caption(f"📊 Duration: {duration:.1f} seconds")
            
            # Run Demucs
            output_dir = run_demucs(
                audio_file_path,
                audio_format,
                selected_model,
                shift_trick,
                overlap,
                config.OUTPUT_DIR
            )
            
            if output_dir:
                # Build path to separated tracks
                track_dir = os.path.join(
                    output_dir,
                    selected_model,
                    os.path.splitext(safe_filename)[0]
                )
                
                if os.path.exists(track_dir):
                    output_dirs.append(track_dir)
                    st.success(f"✅ {uploaded_file.name} separated successfully!")
                    
                    # Display output audio files
                    audio_files = [
                        f for f in os.listdir(track_dir)
                        if f.endswith(('.mp3', '.wav', '.flac'))
                    ]
                    
                    if audio_files:
                        cols = st.columns(min(len(audio_files), 4))
                        for i, audio_file in enumerate(audio_files):
                            with cols[i % 4]:
                                st.caption(f"🎵 {audio_file}")
                                st.audio(os.path.join(track_dir, audio_file))
                else:
                    st.error(f"❌ Output directory not found for {uploaded_file.name}")
            else:
                st.error(f"❌ Failed to process {uploaded_file.name}")
                
        except Exception as e:
            st.error(f"❌ Error processing {uploaded_file.name}: {str(e)}")
    
    # Complete progress
    progress_bar.progress(1.0)
    status_text.success(f"✅ Completed processing {len(output_dirs)}/{total_files} files")
    
    # Cleanup temporary upload files
    for temp_file in temp_files:
        cleanup_files(temp_file)
    
    return output_dirs


def main():
    """Main application logic"""
    display_header()
    
    # Sidebar for settings
    with st.sidebar:
        st.header("⚙️ Settings")
        
        # Model selection
        selected_model = st.selectbox(
            "Select Demucs Model",
            list(config.DEMUCS_MODELS.keys()),
            format_func=lambda x: f"{x}",
            help="Choose the separation model"
        )
        st.caption(config.DEMUCS_MODELS[selected_model])
        
        # Output format
        audio_format = st.selectbox(
            "Output Format",
            ["wav", "mp3", "flac"],
            help="Format for separated tracks"
        )
        
        # Advanced options
        with st.expander("🔧 Advanced Options"):
            shift_trick = st.slider(
                "Shift Trick",
                min_value=0,
                max_value=10,
                value=config.DEFAULT_SHIFTS,
                help="Number of random shifts for better quality (slower)"
            )
            
            overlap = st.slider(
                "Overlap",
                min_value=0.0,
                max_value=0.9,
                value=config.DEFAULT_OVERLAP,
                step=0.05,
                help="Overlap percentage between prediction windows"
            )
        
        st.divider()
        st.caption(f"Max file size: {config.MAX_FILE_SIZE_MB}MB")
        st.caption(f"Max files per batch: {config.MAX_FILES_PER_BATCH}")
    
    # Main content area
    st.header("📤 Upload Audio Files")
    
    uploaded_files = st.file_uploader(
        "Choose audio files",
        type=config.ALLOWED_EXTENSIONS,
        accept_multiple_files=True,
        help=f"Supported formats: {', '.join(config.ALLOWED_EXTENSIONS).upper()}"
    )
    
    # Display uploaded files info
    if uploaded_files:
        st.info(f"📁 {len(uploaded_files)} file(s) uploaded")
        for f in uploaded_files:
            st.caption(f"• {f.name} ({f.size / (1024*1024):.2f} MB)")
    
    # Separation button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        separate_button = st.button(
            '🎯 Separate Audio',
            type="primary",
            use_container_width=True
        )
    
    # Process files on button click
    if separate_button:
        # Validate uploads
        is_valid, error_msg = validate_uploads(uploaded_files)
        
        if not is_valid:
            st.error(f"❌ {error_msg}")
        else:
            st.divider()
            st.header("🔄 Processing")
            
            # Process files
            with st.spinner("Separating audio... This may take a while."):
                output_dirs = process_audio_files(
                    uploaded_files,
                    selected_model,
                    audio_format,
                    shift_trick,
                    overlap
                )
            
            # Store in session state
            st.session_state.output_dirs = output_dirs
            st.session_state.processing_complete = True
    
    # Download section (persistent across reruns)
    if st.session_state.processing_complete and st.session_state.output_dirs:
        st.divider()
        st.header("📥 Download Results")
        
        # Create ZIP
        with st.spinner("Creating ZIP archive..."):
            zip_path = create_zip(st.session_state.output_dirs, "spectra_output.zip")
        
        if zip_path and os.path.exists(zip_path):
            with open(zip_path, "rb") as f:
                st.download_button(
                    label="⬇️ Download All Tracks (ZIP)",
                    data=f,
                    file_name="spectra_output.zip",
                    mime="application/zip",
                    type="primary",
                    use_container_width=True
                )
            
            # Optional: Add cleanup button
            if st.button("🗑️ Clear Results", help="Clear results and free up space"):
                cleanup_files(zip_path)
                for output_dir in st.session_state.output_dirs:
                    cleanup_files(output_dir)
                st.session_state.processing_complete = False
                st.session_state.output_dirs = []
                st.rerun()
    
    # Footer
    st.divider()
    st.caption("Built with ❤️ using Streamlit and Demucs")
    st.caption("[GitHub](https://github.com/vivekd16/Spectra) | [Report an Issue](https://github.com/vivekd16/Spectra/issues)")


if __name__ == "__main__":
    main()
