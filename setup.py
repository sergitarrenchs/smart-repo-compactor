#!/usr/bin/env python3
"""
Setup script for Smart Repo Compactor
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the contents of README file
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text()

setup(
    name="smart-repo-compactor",
    version="1.0.0",
    author="Sergi & Claude",
    author_email="your.email@example.com",
    description="Transform entire codebases into intelligent, AI-friendly summaries",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/smart-repo-compactor",
    py_modules=["compact_repo"],
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Documentation",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
    install_requires=[
        # No external dependencies - uses only Python standard library
    ],
    entry_points={
        "console_scripts": [
            "compact-repo=compact_repo:main",
        ],
    },
    keywords="code analysis, documentation, ai, codebase, repository, summary",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/smart-repo-compactor/issues",
        "Source": "https://github.com/yourusername/smart-repo-compactor",
        "Documentation": "https://github.com/yourusername/smart-repo-compactor/docs",
    },
)