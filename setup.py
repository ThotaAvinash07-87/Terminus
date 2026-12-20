#!/usr/bin/env python3
"""Setup script for TerminusECE."""

from setuptools import setup, find_packages

setup(
    name="terminus-ece",
    version="1.0.0",
    description="The Unified, Keyboard-Driven Terminal Workspace for Electrical and Computer Engineering",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    author="TerminusECE Team",
    author_email="community@terminus-ece.org",
    url="https://github.com/ThotaAvinash07-87/TerminusECE",
    license="MIT",
    packages=find_packages(),
    py_modules=["Terminus", "main"],
    python_requires=">=3.8",
    install_requires=[
        "rich>=13.0.0",
        "numpy>=1.20.0",
        "scipy>=1.7.0",
    ],
    extras_require={
        "full": [
            "matplotlib>=3.5.0",
            "Pillow>=9.0.0",
            "pyserial>=3.5",
            "textual>=0.40.0",
        ],
        "dev": [
            "pytest>=7.0.0",
            "coverage>=7.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "terminus=Terminus:main",
            "terminus-ece=Terminus:main",
        ],
    },
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Environment :: Console",
        "Intended Audience :: Education",
        "Intended Audience :: Science/Research",
        "Intended Audience :: Manufacturing",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Topic :: Scientific/Engineering :: Electronic Design Automation (EDA)",
        "Topic :: Scientific/Engineering :: Mathematics",
    ],
)
