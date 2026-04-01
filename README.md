# Batch EML to PDF Converter

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)

The Batch EML to PDF Converter is a specialized utility designed for the efficient, high-fidelity conversion of electronic mail files (`.eml`) into portable document format (PDF). Built with Python, this application provides a streamlined graphical user interface (GUI) to facilitate bulk processing for legal, archival, and administrative workflows.

## Features

- **Automated Batch Processing**  
  Convert multiple files within a selected directory simultaneously, eliminating manual per-file operations
- **Intuitive Graphical Interface**  
  Clean Tkinter-based UI accessible to users of all technical skill levels
- **Standard-Compliant Rendering**  
  Uses WeasyPrint engine for accurate HTML/CSS rendering in PDF output
- **Optimized Dependency Management**  
  Configured for `uv` package manager for rapid environment setup

## System Dependencies (Crucial)

The `eml2pdf` library requires non-Python system libraries (Pango/GObject). **The application will fail without these.**

### Windows
1. Download the latest [GTK3 Runtime Installer](https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer/releases)
2. During installation:
   - **Must enable** "Set up PATH environment variable to include GTK+"
3. Verify installation:
   ```powershell
   where libcairo-2.dll
   ```
4. **Restart all terminals and IDEs** (e.g., VS Code) to load updated PATH

### macOS
```bash
brew install pango
```

### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install libpango-1.0-0 libpangoft2-1.0-0
```

## Execution Instructions

### Recommended: Deployment via uv
```bash
uv run app.py
```

### Manual Deployment
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Launch application:
   ```bash
   python app.py
   ```

## Project Structure
```
├── app.py                # Main application script (GUI + conversion logic)
├── requirements.txt      # Python dependency specifications
├── .gitignore            # Version control exclusion rules
└── README.md             # This documentation file
```

## Troubleshooting & Technical Notes

| Issue | Resolution |
|-------|------------|
| **Windows DLL errors**<br>(`OSError: no library called "cairo"`) | Verify GTK3 installer enabled PATH modification and restart all terminals |
| **GUI unresponsiveness** during batch processing | Normal behavior - monitor destination folder for real-time progress |
| **Missing remote assets**<br>(images/stylesheets) | Requires active internet connection during conversion |
| **macOS/Linux rendering issues** | Confirm `pango` installation with `pango-view --version` |

## Credits & Licensing

> *"I spent over 30 minutes searching the web for a free and good EML to PDF converter and couldn’t find any satisfactory one for my demands. So I decided to build one."*

This software is provided **free for personal and professional use** under the MIT License. Contributions are welcome!

---