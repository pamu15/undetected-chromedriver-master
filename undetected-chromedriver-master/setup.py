from setuptools import setup, find_packages

setup(
    name="undetected-chromedriver-automation",
    version="1.0.0",
    description="Automation and web scraping project using Undetected ChromeDriver and Selenium",
    author="Your Name",
    author_email="your-email@example.com",
    packages=find_packages(),
    install_requires=[
        "undetected-chromedriver",
        "selenium",
        "pandas"
    ],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "run-bot=main:main"
        ]
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
