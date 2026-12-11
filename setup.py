from setuptools import setup, find_packages

setup(
    name="lumen-workbench-147",
    version="0.1.0",
    packages=find_packages(),
    python_requires=">=3.9",
    install_requires=[
        "pyyaml>=6.0",
    ],
    entry_points={
        "console_scripts": [
            "lumen=app.main:main",
        ],
    },
)
