from setuptools import setup, find_packages

setup(
    name="monday-cli",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "click>=8.1.0",
        "requests>=2.31.0",
        "gql>=3.4.0",
        "python-dotenv>=1.0.0",
    ],
    entry_points={
        "console_scripts": [
            "monday-cli=monday_cli.main:cli",
        ],
    },
)