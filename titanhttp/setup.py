from setuptools import setup, find_packages

setup(
    name="titanhttp",
    version="1.2.0",
    packages=find_packages(),
    python_requires=">=3.10",
    entry_points={"console_scripts": ["titanhttp=titanhttp.cli.main:main"]},
    description="Pure Python HTTP Arsenal — zero dependencies, modular architecture",
    author="<!> Rapp_Develop <!>",
    classifiers=[
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
    ],
)
