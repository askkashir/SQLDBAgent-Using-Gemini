"""
Setup script for LangChain Gemini SQL Agent.
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the README file
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding='utf-8')

# Read requirements
requirements = []
with open('requirements.txt', 'r') as f:
    requirements = [line.strip() for line in f if line.strip() and not line.startswith('#')]

setup(
    name="langchain-gemini-sql-agent",
    version="1.0.0",
    author="LangChain SQL Agent Team",
    author_email="team@langchain-sql-agent.com",
    description="A secure SQL agent that converts natural language queries to safe, parameterized SQL using Google's Gemini API and LangChain framework.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/langchain-sql-agent/gemini-sql-agent",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Database",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-asyncio>=0.21.0",
            "pytest-cov>=4.0.0",
            "black>=22.0.0",
            "flake8>=4.0.0",
            "mypy>=0.950",
        ],
        "docs": [
            "sphinx>=4.0.0",
            "sphinx-rtd-theme>=1.0.0",
            "myst-parser>=0.18.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "gemini-sql-agent=src.agent.gemini_sql_agent:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.json", "*.yaml", "*.yml", "*.txt", "*.md"],
    },
    keywords=[
        "langchain",
        "gemini",
        "sql",
        "agent",
        "database",
        "nlp",
        "ai",
        "security",
        "sql-injection-prevention"
    ],
    project_urls={
        "Bug Reports": "https://github.com/langchain-sql-agent/gemini-sql-agent/issues",
        "Source": "https://github.com/langchain-sql-agent/gemini-sql-agent",
        "Documentation": "https://langchain-sql-agent.readthedocs.io/",
    },
)
