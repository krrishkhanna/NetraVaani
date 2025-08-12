from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="netravaani",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Real-time hand gesture recognition system using OpenCV & MediaPipe",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/NetraVaani",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Image Processing",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.10",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.0",
            "black>=21.0",
            "flake8>=3.8",
        ],
    },
    entry_points={
        "console_scripts": [
            "netravaani=demo:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.json", "*.md", "*.txt"],
    },
    keywords="computer-vision, hand-tracking, gesture-recognition, opencv, mediapipe, python, machine-learning, real-time, ai, research",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/NetraVaani/issues",
        "Source": "https://github.com/yourusername/NetraVaani",
        "Documentation": "https://github.com/yourusername/NetraVaani/wiki",
    },
) 