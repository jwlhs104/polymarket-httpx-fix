from setuptools import setup, find_packages
from setuptools.command.install import install
from setuptools.command.develop import develop
import sys
import subprocess


class PostInstallCommand(install):
    """Post-installation for installation mode."""
    def run(self):
        install.run(self)
        # Apply the patch after installation
        subprocess.call([sys.executable, '-m', 'polymarket_httpx_fix.patch'])


class PostDevelopCommand(develop):
    """Post-installation for development mode."""
    def run(self):
        develop.run(self)
        # Apply the patch after installation
        subprocess.call([sys.executable, '-m', 'polymarket_httpx_fix.patch'])


with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()


setup(
    name="polymarket-httpx-fix",
    version="0.1.0",
    author="Johnny",
    description="Patches httpx to fix Polymarket API JSON compatibility issues",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/polymarket-httpx-fix",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.8",
    install_requires=[
        "httpx>=0.23.0",
        "py-clob-client>=0.0.1",
    ],
    cmdclass={
        'install': PostInstallCommand,
        'develop': PostDevelopCommand,
    },
    entry_points={
        'console_scripts': [
            'polymarket-httpx-patch=polymarket_httpx_fix.patch:apply_patch',
        ],
    },
)
