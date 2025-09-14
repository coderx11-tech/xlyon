import subprocess
import sys
import os

def install(pkg):
    # Search xlibs for Python packages first
    xlibs_path = os.path.join(os.path.dirname(__file__), '..', 'xlibs')
    pkg_path = os.path.join(xlibs_path, pkg)
    setup_file = os.path.join(pkg_path, 'setup.py')
    if os.path.exists(setup_file):
        print(f"Installing Python lib '{pkg}' from xlibs...")
        subprocess.check_call([sys.executable, setup_file, 'install'])
        return
    # Fallback to pip for Python packages
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", pkg])
        print(f"Installed Python package: {pkg}")
    except Exception as e:
        print("Failed to install via pip. Trying Xlyon registry...")
        # TODO: Search and install from Xlyon registry
        print("Xlyon registry feature coming soon.")

def publish(pkg_path):
    # Upload package to Xlyon registry (stub)
    print(f"Publishing {pkg_path} to Xlyon registry... [stub]")

def main():
    if len(sys.argv) < 3:
        print("Usage: xip <install/publish> <package>")
        return
    cmd = sys.argv[1]
    pkg = sys.argv[2]
    if cmd == "install":
        install(pkg)
    elif cmd == "publish":
        publish(pkg)
    else:
        print("Unknown command:", cmd)

if __name__ == "__main__":
    main()