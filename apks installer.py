import os
import zipfile
import subprocess
import sys
import shutil

def install_apkm(file_path, adb_path):
    if not os.path.exists(adb_path):
        print(f"Error: 'adb' not found at {adb_path}")
        sys.exit(1)
    
    if not os.path.exists(file_path):
        print(f"Error: File not found: {file_path}")
        sys.exit(1)
    
    extract_path = "temp_apks"
    with zipfile.ZipFile(file_path, 'r') as zip_ref:
        zip_ref.extractall(extract_path)
    
    apks = [os.path.join(extract_path, f) for f in os.listdir(extract_path) if f.endswith('.apk')]
    
    if not apks:
        print("Error: No APK files found in the archive.")
        sys.exit(1)
    
    print(f"Installing {len(apks)} components...")
    result = subprocess.run([adb_path, "install-multiple"] + apks)
    
    if result.returncode == 0:
        print("Installation successful!")
    else:
        print(f"Installation failed with code {result.returncode}")
    
    print("Cleaning up...")
    shutil.rmtree(extract_path)

if __name__ == "__main__":
    adb_path = input("Enter the path to adb.exe (or leave empty for default 'adb'): ").strip().strip('"')
    if not adb_path:
        adb_path = "adb"  # Use system PATH if not specified
    apks_path = input("Enter the path to the APKS file: ").strip().strip('"')
    install_apkm(apks_path, adb_path)