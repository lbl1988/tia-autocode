"""setup.py - 安装脚本"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="tia-autocode",
    version="1.0.0",
    author="Development Team",
    author_email="",
    description="TIA V21自动组态代码生成工具",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "pydantic>=1.10.0",
        "pyyaml>=6.0",
        "jinja2>=3.0",
        "attrs>=21.0",
    ],
    entry_points={
        "console_scripts": [
            "tia-autocode=src.__main__:main",
        ],
    },
)
