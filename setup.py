#!/usr/bin/env python3
"""
NetDiag-CLI Setup Configuration
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
this_directory = Path(__file__).parent
long_description = ""
readme_path = this_directory / "README.md"
if readme_path.exists():
    long_description = readme_path.read_text(encoding="utf-8")

# Read version
version = "1.0.0"
init_path = this_directory / "netdiag" / "__init__.py"
if init_path.exists():
    content = init_path.read_text()
    for line in content.split("\n"):
        if line.startswith("__version__"):
            version = line.split('"')[1]
            break

setup(
    name="netdiag-cli",
    version=version,
    author="NetDiag Team",
    author_email="netdiag@example.com",
    description="A powerful network diagnostic command-line tool",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/username/netdiag-cli",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "Intended Audience :: System Administrators",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: System :: Networking",
        "Topic :: Utilities",
    ],
    python_requires=">=3.8",
    install_requires=[
        # No required dependencies - uses standard library
    ],
    extras_require={
        "dns": ["dnspython>=2.0.0"],
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "netdiag=netdiag.cli:main",
        ],
    },
    keywords="network diagnostic ping dns port scanner http speed test cli tool",
    project_urls={
        "Bug Reports": "https://github.com/username/netdiag-cli/issues",
        "Source": "https://github.com/username/netdiag-cli",
    },
)
