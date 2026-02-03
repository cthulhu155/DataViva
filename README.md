# 📊 DataViva - Excel Processor

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![PyQt6](https://img.shields.io/badge/GUI-PyQt6-green)](https://riverbankcomputing.com/software/pyqt/intro)
[![License](https://img.shields.io/badge/License-MIT-purple)]()
[![Language](https://img.shields.io/badge/Languages-English%20%7C%20Español-orange)]()

**DataViva** is a powerful desktop application designed to streamline the analysis and visualization of Excel data. It allows users to load datasets, generate frequency tables, cross-tabulations, and export professional reports with dynamic charts automatically.

---

## ✨ Features

- **📊 Dynamic Analysis:** Calculate frequencies and cross-tabulations instantly.
- **📈 Automated Charting:** Generate Bar, Column, and Pie charts on the fly.
- **🌍 Internationalization (i18n):** Fully localized interface in **English** and **Spanish**.
- **📑 Multi-Session Workflow:** Work on multiple analysis tabs simultaneously.
- **💾 Smart Export:**
  - Export charts and tables to Excel perfectly formatted.
  - Append sheets to existing files or create new reports.
- **🎨 Modern UI:** Sleek interface built with PyQt6 and custom styling.

## 🚀 Installation

This project uses [uv](https://github.com/astral-sh/uv) for fast dependency management.

> **⚠️ Requirement:** Microsoft Excel must be installed (Windows or macOS). Linux is not supported.

**Prerequisite: Install uv**

```bash
# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# macOS
curl -LsSf https://astral.sh/uv/install.sh | sh

# Alternative (via pip)
pip install uv
```

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/cthulhu155/DataViva.git
    cd DataViva
    ```

2.  **Initialize environment with uv:**

    ```bash
    # Create virtual environment
    uv venv

    # Activate environment (Windows)
    .venv\Scripts\activate

    # Activate environment (macOS)
    source .venv/bin/activate

    # Install dependencies
    uv sync
    ```

3.  **Run the application:**
    ```bash
    python main.py
    ```

## Installation (pip standard)

If you prefer standard pip:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install .
python main.py
```

## 📖 Usage Guide

1.  **Load Data:** Click "Load Excel" (or "Cargar Excel") to select your dataset.
2.  **Select Columns:** Choose variables from the list to analyze.
3.  **Visualize:** Select chart types (Columns, Bars, Pie) and preview them instantly.
4.  **Process:** Click "Process" to export the analysis to an Excel report.

## 📦 Building the Executable

You can pack DataViva into a standalone bundle using **PyInstaller**.

1.  **Install PyInstaller** (Dev dependency):

    ```bash
    uv add --dev pyinstaller
    ```

2.  **Generate the executable**:

    **Windows (PowerShell):**

    ```powershell
    uv run pyinstaller --noconfirm --onedir --windowed --name "DataViva" --icon "assets/LogoS.png" --add-data "assets;assets" main.py
    ```

    **macOS (Terminal):**

    ```bash
    uv run pyinstaller --noconfirm --onedir --windowed --name "DataViva" --icon "assets/LogoS.png" --add-data "assets:assets" main.py
    ```

    _Note: On macOS, the separator in `--add-data` is `:` instead of `;`._

3.  The results will be generated in the `dist/` folder. On macOS, this will be a `DataViva.app` bundle.

> **💡 Pro Tip:** After the first build, a `DataViva.spec` file is created. You can use it for subsequent builds to maintain the same configuration without typing the full command:
>
> ```bash
> uv run pyinstaller DataViva.spec
> ```

## 🏗 Project Structure

```text
DataViva/
├── assets/             # Static assets (images, icons)
├── src/                # Source code
│   ├── i18n/               # Internationalization system
│   │   ├── __init__.py
│   │   ├── language_manager.py
│   │   └── translations.py
│   ├── models/             # Application data models
│   │   └── analysis_state.py
│   ├── services/           # Core business logic (Pandas, xlwings)
│   │   ├── data_processor.py
│   │   └── excel_handler.py
│   ├── ui/                 # User Interface (PyQt6)
│   │   ├── components/     # Reusable UI components
│   │   ├── app_imports.py  # Centralized dependencies
│   │   ├── main_window.py
│   │   └── styles.py
│   └── utils/              # Utility functions
│       ├── helpers.py
│       └── temp_methods.py
├── main.py             # Application entry point
├── pyproject.toml      # Dependency definitions (uv)
└── README.md           # Project documentation
```

## 🤝 Contributing

Contributions are welcome! If you'd like to improve DataViva, please follow these steps:

1.  **Fork the Repository**
2.  **Create your Feature Branch** (`git checkout -b feature/NewFeature`)
3.  **Commit your Changes** (`git commit -m 'Add some NewFeature'`)
4.  **Push to the Branch** (`git push origin feature/NewFeature`)
5.  **Open a Pull Request**

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
