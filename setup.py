from setuptools import setup

setup(
    name="my_downloader",
    version="0.1",
    py_modules=["main"], # اسم ملف البايثون بدون .py
    install_requires=[
        "yt_dlp", # أو أي مكتبات يعتمد عليها برنامجك
        "imageio_ffmpeg",
    ],
    entry_points={
        'console_scripts': [
            'lib = main:main', 
        ],
    },
)