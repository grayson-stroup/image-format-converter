# Image Format Converter

A beautiful, modern GUI application for converting images between multiple formats. Built with **CustomTkinter** for a sleek, rounded-corner design inspired by iOS and modern web interfaces.

![Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

<img src="imageFormatConverter.png" alt="Image Format Converter App" width="500">

## ✨ Features

- 🎨 **Ultra-Modern UI** - Rounded corners, smooth animations, and contemporary design language
- 🌙 **Beautiful Dark Theme** - Elegant dark interface with vibrant blue accents
- 📁 **Batch Conversion** - Convert multiple images at once with progress tracking
- 🔄 **Multi-Format Support** - Convert between PNG, JPEG, WEBP, GIF, BMP, TIFF, and SVG
- ✂️ **Background Removal** - Remove backgrounds when converting to transparent formats (PNG, WEBP, GIF, TIFF)
- ⚡ **Fast & Efficient** - Background processing keeps the UI responsive
- 🎯 **Smart Handling** - Automatic transparency conversion for formats like JPEG
- 📊 **Real-time Status** - Live progress updates with animated status messages
- 💾 **Flexible Output** - Choose custom output folder or use source location
- 🎨 **iOS-Inspired Design** - Follows modern design trends with card-based layout
- ✓ **Status Indicators** - Visual feedback for required and optional fields
- 🔒 **Privacy-Friendly** - Smart path display protects personal information in screenshots

## 🖼️ Supported Formats

Convert **from** and **to** any of these formats:

| Format | Extension | Notes |
|--------|-----------|-------|
| PNG | `.png` | Supports transparency |
| JPEG | `.jpg`, `.jpeg` | No transparency support |
| WEBP | `.webp` | Modern web format |
| GIF | `.gif` | Animation support |
| BMP | `.bmp` | Windows bitmap |
| TIFF | `.tiff`, `.tif` | High-quality format |
| SVG | `.svg` | Vector format (requires Cairo)* |

\* **SVG Note:** Converting FROM SVG to raster formats requires the Cairo library. Converting raster images TO SVG is not supported (SVG is a vector format).

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)
- tkinter (see installation steps below)

### Installation

1. **Clone or download this repository**

2. **Install tkinter support (macOS with Homebrew Python):**

If you're using Homebrew Python on macOS, you need to install tkinter:

```bash
# For Python 3.13 (check your version with: python3 --version)
brew install python-tk@3.13

# Or for other versions:
# brew install python-tk@3.12
# brew install python-tk@3.11
```

**Alternative:** Use the system Python that comes with macOS (already has tkinter):
```bash
/usr/bin/python3 -m pip install --user customtkinter Pillow rembg cairosvg
/usr/bin/python3 convertImage.py
```

3. **Install Python dependencies (including CustomTkinter):**

```bash
pip3 install -r requirements.txt
```

Or install manually:
```bash
pip3 install customtkinter Pillow rembg cairosvg
```

3. **(Optional) For SVG support**, install Cairo library:

**macOS:**
```bash
brew install cairo
```

**Ubuntu/Debian:**
```bash
sudo apt-get install libcairo2-dev
```

**Windows:**
- Download from [cairographics.org](https://www.cairographics.org/download/)

### Run the Application

```bash
python3 convertImage.py
```

Or simply:
```bash
python convertImage.py
```

> **Note:** On macOS and many Linux systems, you may need to use `python3` instead of `python`.

## 📖 Usage

### Step-by-Step Guide

1. **Launch the app** by running `python3 convertImage.py`

2. **Select your images:**
   - Click "📁 Browse Files..."
   - Select one or more images (hold Cmd/Ctrl for multiple)
   - Supported input formats will be shown

3. **Choose output format:**
   - Select from the dropdown menu (PNG, JPEG, WEBP, etc.)
   - For transparent formats (PNG, WEBP, GIF, TIFF), optionally check "Remove background"

4. **Set output location (optional):**
   - Click "Browse Folder" to choose where to save
   - Leave default to save in the same folder as source files
   - Green checkmark (✓) indicates output location is set

5. **Convert:**
   - Click "Convert Images"
   - Watch the status window for progress with animated messages
   - A popup will confirm when complete!

### Example Workflows

**Converting screenshots to JPEG:**
1. Select your PNG screenshots
2. Choose "JPEG" from dropdown
3. Click Convert
4. Done! Files are saved with JPEG extension

**Batch converting for web:**
1. Select multiple images of any format
2. Choose "WEBP" for modern web format
3. Select output folder
4. Convert and upload to your website!

## 🎨 UI Features

Built with **CustomTkinter** for a premium, modern experience:

- **Rounded Corners** - Smooth 15-20px corner radius on all cards and buttons (iOS-style)
- **Card-Based Layout** - Three-column design with organized sections
- **Modern Dark Theme** - Elegant dark background with bright text
- **Vibrant Blue Buttons** - #2A7AE8 accent color with hover effects
- **Status Indicators** - Visual feedback (✓ green, ○ grey) for field completion
- **Progress Bar** - Visual feedback during conversion with disabled appearance when inactive
- **Animated Messages** - Fun "thinking messages" every 8-10 seconds during conversion
- **Color-coded Status:**
  - 🟢 Green = Success
  - 🔴 Red = Error  
  - 🔵 Blue = Info
- **Responsive Design** - Adapts gracefully to window resizing
- **Native File Dialogs** - Familiar system file/folder pickers
- **Privacy-Friendly Paths** - Smart display (`.../Desktop`) protects personal info
- **Modern Typography** - System fonts optimized for readability
- **Auto-Focus** - Window automatically appears on top when launched

## 🔧 Technical Details

### Image Processing

- **High Quality:** JPEG and WEBP conversions use 95% quality setting
- **Background Removal:** Optional background removal for transparent formats using rembg
- **Transparency Handling:** Automatically converts RGBA to RGB for JPEG (white background)
- **Color Modes:** Intelligent color space conversion based on format requirements
- **Memory Efficient:** Processes images in-memory without temporary files

### Architecture

- **GUI Framework:** CustomTkinter (modern UI library built on tkinter)
- **Design Style:** iOS-inspired with rounded corners and three-card layout
- **Image Processing:** Pillow (PIL fork)
- **Background Removal:** rembg (AI-powered background removal)
- **SVG Rendering:** CairoSVG (optional dependency)
- **Async Processing:** Threading for non-blocking conversions
- **Progress Tracking:** Real-time progress bar and animated status messages
- **Theme:** Dark mode with blue accent colors (#2A7AE8)

## 🛠️ Troubleshooting

### "No module named 'customtkinter'"
Install CustomTkinter:
```bash
pip install customtkinter
```

### "No module named '_tkinter'" or "No module named 'tkinter'"

This is common with Homebrew Python on macOS.

**Solution 1: Install python-tk via Homebrew (Recommended for Homebrew Python)**
```bash
# Check your Python version first
python3 --version

# Install matching tkinter package
brew install python-tk@3.13  # Use your Python version (3.11, 3.12, 3.13, etc.)
```

**Solution 2: Use macOS System Python (Easiest)**
```bash
# Deactivate any virtual environment first
deactivate

# Use system Python (already has tkinter)
/usr/bin/python3 -m pip install --user customtkinter Pillow rembg cairosvg
/usr/bin/python3 convertImage.py
```

**Solution 3: Reinstall Python from python.org**
- Download Python from [python.org](https://www.python.org/downloads/)
- This version includes tkinter by default

**Linux:**
- **Ubuntu/Debian:** `sudo apt-get install python3-tk`

### SVG Support Not Available
The app works fine for all raster formats without Cairo. To add SVG support:
```bash
# macOS
brew install cairo

# Ubuntu/Debian
sudo apt-get install libcairo2-dev
```

### JPEG Transparency Warning
JPEG doesn't support transparency. The app automatically:
- Converts transparent backgrounds to white
- Displays which files were converted in the status log

### Long Paths Cut Off
The app truncates very long paths in the UI for readability. The full path is still used for saving files and shown in the status log.

## 📝 Requirements

```
customtkinter>=5.2.0  # Modern UI framework with rounded corners
Pillow>=9.0.0         # Image processing
rembg>=2.0.0          # AI-powered background removal
cairosvg>=2.5.2       # SVG support (optional)
```

### Why CustomTkinter?

CustomTkinter provides a modern, professional UI experience:
- ✅ Automatic dark mode support
- ✅ Rounded corners on all widgets (15px radius)
- ✅ Modern color schemes
- ✅ Smooth hover animations
- ✅ Better looking than standard tkinter
- ✅ iOS and modern web design aesthetics

## 🤝 Contributing

This is a personal project shared for educational and practical use. While I appreciate interest in the project:

- 🐛 **Bug Reports**: Feel free to open issues for bugs you encounter
- 💡 **Feature Requests**: You can suggest features, but I may not implement them
- 🔧 **Pull Requests**: I review PRs when time permits, but responses may be slow
- 📚 **Documentation**: Improvements to docs are always welcome!

**Note:** This project is maintained on a best-effort basis in my spare time. I may not be able to respond to all issues or requests promptly. Feel free to fork the project for your own needs!

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

This means you're free to use, modify, and distribute this software for personal or commercial use.

## 🔮 Future Enhancements

- [ ] Drag-and-drop file support
- [ ] Quality settings slider
- [ ] Image preview before conversion
- [ ] Resize/scale options
- [ ] Batch rename functionality
- [ ] Support for additional formats (HEIC, ICO, PDF)
- [ ] Conversion presets (Web Optimized, Print Quality, etc.)

## 💡 Tips

- **Batch Processing:** Select all files at once for faster workflow
- **Web Images:** Use WEBP for best quality-to-size ratio for websites
- **Print Quality:** Use TIFF or PNG for high-quality prints
- **Email Attachments:** Convert to JPEG to reduce file size

---

Made with ❤️ for easy image conversion

