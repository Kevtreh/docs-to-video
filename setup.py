from setuptools import setup, find_packages

setup(
    name="docx-to-video",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "opencv-python>=4.5.0",
        "Pillow>=8.0.0",
        "python-docx>=0.8.0",
    ],
    entry_points={
        "console_scripts": [
            "docx-to-video=src.cli:main",
        ],
    },
    python_requires=">=3.8",
)
