"""
Utility functions for Spectra
"""
import os
import zipfile
import subprocess
import logging
from pathlib import Path
from typing import List, Optional

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def sanitize_filename(filename: str) -> str:
    """
    Sanitize filename to prevent path traversal attacks
    """
    # Get just the filename without any directory components
    return os.path.basename(filename)


def validate_file_size(file_size: int, max_size_mb: int) -> bool:
    """
    Validate file size is within limits
    """
    max_size_bytes = max_size_mb * 1024 * 1024
    return file_size <= max_size_bytes


def run_demucs(
    audio_file_path: str,
    audio_format: str,
    model: str,
    shift_trick: int,
    overlap: float,
    output_dir: str
) -> Optional[str]:
    """
    Run Demucs audio separation
    
    Args:
        audio_file_path: Path to input audio file
        audio_format: Output format (wav, mp3, flac)
        model: Demucs model to use
        shift_trick: Number of shifts for shift trick
        overlap: Overlap percentage
        output_dir: Output directory
        
    Returns:
        Path to output directory or None on error
    """
    try:
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        command = [
            'demucs',
            '-n', model,
            '-o', output_dir,
            '--shifts', str(shift_trick),
            '--overlap', str(overlap),
            audio_file_path
        ]
        
        # Add format flag
        if audio_format == 'mp3':
            command.insert(6, '--mp3')
        elif audio_format == 'flac':
            command.insert(6, '--flac')
            
        logger.info(f"Running command: {' '.join(command)}")
        
        result = subprocess.run(
            command,
            check=True,
            capture_output=True,
            text=True
        )
        
        logger.info(f"Demucs completed successfully for {audio_file_path}")
        return output_dir
        
    except subprocess.CalledProcessError as e:
        logger.error(f"Demucs failed: {e.stderr}")
        return None
    except Exception as e:
        logger.error(f"Unexpected error in run_demucs: {str(e)}")
        return None


def create_zip(output_dirs: List[str], zip_name: str = "output.zip") -> Optional[str]:
    """
    Create a ZIP archive of output directories
    
    Args:
        output_dirs: List of directories to include
        zip_name: Name of output ZIP file
        
    Returns:
        Path to ZIP file or None on error
    """
    try:
        with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for dir_path in output_dirs:
                if not os.path.exists(dir_path):
                    logger.warning(f"Directory not found: {dir_path}")
                    continue
                    
                for root, _, files in os.walk(dir_path):
                    for file in files:
                        file_path = os.path.join(root, file)
                        arcname = os.path.relpath(
                            file_path,
                            start=os.path.dirname(dir_path)
                        )
                        zipf.write(file_path, arcname)
                        
        logger.info(f"Created ZIP archive: {zip_name}")
        return zip_name
        
    except Exception as e:
        logger.error(f"Failed to create ZIP: {str(e)}")
        return None


def cleanup_files(*file_paths: str) -> None:
    """
    Clean up temporary files
    """
    for file_path in file_paths:
        try:
            if os.path.isfile(file_path):
                os.remove(file_path)
                logger.info(f"Cleaned up: {file_path}")
            elif os.path.isdir(file_path):
                import shutil
                shutil.rmtree(file_path)
                logger.info(f"Cleaned up directory: {file_path}")
        except Exception as e:
            logger.warning(f"Failed to cleanup {file_path}: {str(e)}")


def get_audio_duration(file_path: str) -> Optional[float]:
    """
    Get audio file duration in seconds using ffprobe
    
    Args:
        file_path: Path to audio file
        
    Returns:
        Duration in seconds or None if unable to determine
    """
    try:
        result = subprocess.run(
            [
                'ffprobe',
                '-v', 'error',
                '-show_entries', 'format=duration',
                '-of', 'default=noprint_wrappers=1:nokey=1',
                file_path
            ],
            capture_output=True,
            text=True,
            check=True
        )
        return float(result.stdout.strip())
    except (subprocess.CalledProcessError, ValueError, FileNotFoundError):
        # ffprobe not available or failed
        return None
