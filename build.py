import os
import sys
import subprocess
from pathlib import Path

def build():
    print("[PurrGit Build] Start bin building...")
    
    try:
        import PyInstaller
    except ImportError:
        print("[PurrGit Build] PyInstaller not found. Installing...")
        subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller", "aiohttp", "aiofiles"], check=True)

    root = Path(__file__).resolve().parent

    initScript = root / 'src' / '__init__.py'
    
    if not initScript.exists():
        print(f"[ERROR] file {initScript} not found! Try to re-install PurrGit (https://github.com/CodCatDev/PurrGit)")
        sys.exit(1)

    cmd = [
        "pyinstaller",
        "--onefile",
        "--noconfirm",
        "--clean",
        "--name=purrgit",
        "--paths=src",
        "--exclude-module=tkinter",
        "--exclude-module=pygame",
        "--exclude-module=unittest",
        "--exclude-module=pydoc",
        "--exclude-module=sqlite3",
        "--exclude-module=email", 
        str(initScript)
    ]

    assets = root / 'assets'
    print(f"[PurrGit Build] SYSTEM: {sys.platform}")
    if sys.platform.startswith('win'):
        iconPath = assets / 'icon.ico'
        if iconPath.exists():
            cmd.insert(1, f"--icon={iconPath}")
            print(f"[PurrGit Build] found Windows-icon: {iconPath}")

    print(f"[PurrGit Build] running command: {' '.join(cmd)}")
    
    try:
        subprocess.run(cmd, check=True)
        print("\n" + "="*40)
        print("[DONE] Building done!")
        print(f"[INFO] Executable binary for your OS you can found in the '{os.path.abspath('dist')}' dir")
        print("="*40)
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] ERROR BUILDING BINARY: {e}")
        sys.exit(1)

if __name__ == "__main__":
    build()
