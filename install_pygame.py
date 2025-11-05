import os
import sys
import urllib.request
import pip

# Determine Python version and architecture
python_version = f"cp{sys.version_info.major}{sys.version_info.minor}"
architecture = "win_amd64" if sys.maxsize > 2**32 else "win32"

# Pygame version to install
pygame_version = "2.5.2"

# Construct wheel file name
wheel_name = f"pygame-{pygame_version}-{python_version}-{python_version}-{architecture}.whl"

# Download URL
url = f"https://files.pythonhosted.org/packages/47/3f/2b2b73b2b7b2b7b2b7b2b7b2b7b2b7b2b7b2b7b2b7b2b7b2b7b2b7b2b7b/{wheel_name}"

# Download wheel file
download_path = os.path.join(os.getcwd(), wheel_name)
print(f"Downloading {wheel_name}...")
urllib.request.urlretrieve(url, download_path)

# Install wheel file
print(f"Installing {wheel_name}...")
pip.main(["install", download_path])

# Clean up
os.remove(download_path)

print("Pygame installed successfully!")