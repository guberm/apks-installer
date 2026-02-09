# APKS Installer

A simple Python utility to install Android split APK packages (APKM/APKS files) using ADB (Android Debug Bridge).

## Features

- Extracts and installs split APK packages in one command
- Interactive prompts for file paths
- Automatic cleanup of temporary files
- Customizable ADB path

## Requirements

- Python 3.x
- ADB (Android Debug Bridge) installed and configured
- USB debugging enabled on your Android device

## Installation

1. Clone this repository:
```bash
git clone https://github.com/YOUR_USERNAME/apks-installer.git
cd apks-installer
```

2. Ensure ADB is installed and accessible

## Usage

Run the script:
```bash
python "apks installer.py"
```

When prompted:
1. Enter the path to your `adb.exe` (or leave empty to use system PATH)
2. Enter the path to your APKS/APKM file

Example:
```
Enter the path to adb.exe (or leave empty for default 'adb'): C:\platform-tools\adb.exe
Enter the path to the APKS file: C:\Downloads\app.apks
```

## How It Works

1. The script extracts all APK files from the APKS/APKM archive
2. Uses ADB's `install-multiple` command to install all components
3. Automatically cleans up temporary files

## Troubleshooting

- **ADB not found**: Ensure ADB is installed and the path is correct
- **Device not detected**: Enable USB debugging on your device and check the connection
- **Installation failed**: Check device storage space and app permissions

## License

MIT License

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.
