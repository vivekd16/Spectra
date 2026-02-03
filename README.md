# 🎵 Spectra

[![CI](https://github.com/vivekd16/Spectra/workflows/CI/badge.svg)](https://github.com/vivekd16/Spectra/actions)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

Spectra is a powerful Streamlit-based web application for music source separation using [Demucs](https://github.com/facebookresearch/demucs). Separate audio files into individual components such as vocals, drums, bass, and other instruments with just a few clicks.

## ✨ Features

- **🎧 High-Quality Separation**: Powered by state-of-the-art Demucs models
- **📤 Easy Upload**: Drag-and-drop interface for MP3 and WAV files
- **🎛️ Multiple Models**: Choose from htdemucs, htdemucs_ft, and mdx_extra_q
- **⚙️ Customizable Settings**: Configure output format, shift trick, and overlap
- **📦 Batch Processing**: Process multiple audio files simultaneously
- **⬇️ Convenient Downloads**: Download individual tracks or everything as a ZIP
- **🔒 Secure**: Filename sanitization and file size validation
- **📊 Progress Tracking**: Real-time progress indicators
- **🎨 Modern UI**: Clean, intuitive interface with emoji icons

## 🚀 Live Demo

Check out the live demo: [**Spectra on Streamlit Cloud**](https://spectra-7wejilybx6qfjyk3ilvrrw.streamlit.app/?embed_options=dark_theme)

## 📸 Screenshots

### Main Interface
*Upload interface with model selection and configuration options*

### Processing
*Real-time progress tracking during audio separation*

### Results
*Preview and download separated audio tracks*

## 🛠️ Installation

### Option 1: Local Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/vivekd16/Spectra.git
   cd Spectra
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Install ffmpeg** (optional, for audio duration detection):
   - **Ubuntu/Debian**: `sudo apt-get install ffmpeg`
   - **macOS**: `brew install ffmpeg`
   - **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html)

5. **Run the application**:
   ```bash
   streamlit run app.py
   ```

6. **Open your browser** and navigate to `http://localhost:8501`

### Option 2: Docker

1. **Build and run with Docker Compose**:
   ```bash
   docker-compose up
   ```

2. **Or build manually**:
   ```bash
   docker build -t spectra .
   docker run -p 8501:8501 spectra
   ```

3. **Access the app** at `http://localhost:8501`

## 📖 Usage

1. **Upload Audio Files**
   - Click "Browse files" or drag-and-drop MP3/WAV files
   - Maximum file size: 100MB per file
   - Up to 10 files per batch

2. **Configure Settings**
   - Select a Demucs model (htdemucs recommended for general use)
   - Choose output format (WAV, MP3, or FLAC)
   - Adjust advanced options if needed:
     - **Shift Trick**: Improves quality but increases processing time
     - **Overlap**: Controls overlap between prediction windows

3. **Process Audio**
   - Click "Separate Audio" to start processing
   - Monitor progress in real-time
   - Preview separated tracks in the browser

4. **Download Results**
   - Listen to individual tracks
   - Download all tracks as a ZIP file
   - Clear results when done to free up space

## 🏗️ Architecture

```
Spectra/
├── app.py              # Main Streamlit application
├── config.py           # Configuration settings
├── utils.py            # Utility functions (separation, validation, cleanup)
├── requirements.txt    # Python dependencies
├── tests/              # Unit tests
├── Dockerfile          # Docker configuration
├── docker-compose.yml  # Docker Compose setup
└── .github/            # CI/CD workflows
```

## 🧪 Testing

Run the test suite:

```bash
python -m pytest tests/ -v
```

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Development Setup

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Install dev dependencies: `pip install pytest flake8 black pre-commit`
4. Install pre-commit hooks: `pre-commit install`
5. Make your changes and add tests
6. Run tests: `pytest tests/`
7. Format code: `black .`
8. Commit changes: `git commit -m 'Add amazing feature'`
9. Push to branch: `git push origin feature/amazing-feature`
10. Open a Pull Request

## 📋 Configuration

Edit `config.py` to customize:

- **MAX_FILE_SIZE_MB**: Maximum upload size (default: 100MB)
- **MAX_FILES_PER_BATCH**: Max files per batch (default: 10)
- **ALLOWED_EXTENSIONS**: Supported file formats
- **DEFAULT_MODEL**: Default Demucs model
- **UPLOAD_DIR / OUTPUT_DIR**: Directory paths

## 🐛 Troubleshooting

### "Command 'demucs' not found"
- Ensure demucs is installed: `pip install demucs`
- Check your PATH environment variable

### "Out of memory" errors
- Try processing fewer files at once
- Use a model that requires less memory (htdemucs instead of mdx_extra_q)
- Reduce the shift trick value

### Slow processing
- Processing time depends on:
  - Audio file length
  - Selected model (mdx_extra_q is slower but higher quality)
  - Shift trick value (higher = slower but better)
  - Your hardware (GPU recommended but not required)

### Need help?
Open an issue on [GitHub](https://github.com/vivekd16/Spectra/issues)

## 🎯 Roadmap

- [ ] Support for more audio formats (OGG, M4A)
- [ ] GPU acceleration toggle
- [ ] Drag-and-drop file reordering
- [ ] Audio visualization
- [ ] Comparison mode (A/B testing)
- [ ] Batch export with custom naming
- [ ] Integration with cloud storage (S3, Google Drive)

## 📚 References

- [Demucs by Facebook Research](https://github.com/facebookresearch/demucs) - State-of-the-art music source separation
- [Streamlit](https://streamlit.io/) - Web framework for data apps

## 👥 Contributors

<!-- ALL-CONTRIBUTORS-LIST:START - Do not remove or modify this section -->
<!-- prettier-ignore-start -->
<!-- markdownlint-disable -->
<table>
  <tbody>
    <tr>
      <td align="center" valign="top" width="14.28%"><a href="https://github.com/vivekd16"><br /><sub><b>Vivek Deshmukh</b></sub></a><br /></td>
      <td align="center" valign="top" width="14.28%"><a href="https://github.com/Himanshu-Lohokane"><br /><sub><b>Himanshu Lohokane</b></sub></a><br /></td>
      <td align="center" valign="top" width="14.28%"><a href="https://github.com/Maviyamahagami"><br /><sub><b>Maviya Mahagami</b></sub></a><br /></td>
    </tr>
  </tbody>
</table>

<!-- markdownlint-restore -->
<!-- prettier-ignore-end -->

<!-- ALL-CONTRIBUTORS-LIST:END -->

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⭐ Star History

If you find Spectra useful, please consider giving it a star on GitHub!

---

**Built with ❤️ using Streamlit and Demucs**
