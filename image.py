"""Stage the same verified Linux binaries for an OCI build on any host."""
from pathlib import Path
from setup import install, TARGETS

for platform, arch in (("amd64", "x64"), ("arm64", "arm64")):
    folder = Path("image") / platform
    folder.mkdir(parents=True, exist_ok=True)
    install(TARGETS["Linux", arch], folder)
