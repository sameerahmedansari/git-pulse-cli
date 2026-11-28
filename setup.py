from setuptools import setup

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="git-pulse-cli",
    version="1.0.0",
    author="Sameer Ahmed Ansari",
    description="High-performance Terminal CLI for Developer Productivity, Git Analytics & Project Metrics",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/sameerahmedansari/git-pulse-cli",
    py_modules=["main"],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "git-pulse=main:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Topic :: Software Development :: Version Control :: Git",
    ],
)
