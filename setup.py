#!/usr/bin/env python
from setuptools import (
    find_packages,
    setup,
)

extras_require = {
    "dev": [
        "build>=0.9.0",
        "bump_my_version>=0.19.0",
        "ipython",
        "mypy==1.18.2",
        "pre-commit>=3.4.0",
        "tox>=4.0.0",
        "twine",
        "wheel>=0.38.1",
    ],
    "docs": [
        "sphinx>=6.0.0",
        "sphinx-autobuild>=2021.3.14",
        "sphinx_rtd_theme>=1.0.0",
        "towncrier>=24,<25",
    ],
    "test": [
        "pytest>=7.0.0",
        "pytest-xdist>=2.4.0",
    ],
}

extras_require["dev"] = (
    extras_require["dev"] + extras_require["docs"] + extras_require["test"]
)


with open("./README.md") as readme:
    long_description = readme.read()


setup(
    name="sil-typing",
    # *IMPORTANT*: Don't manually change the version here.
    # See Contributing docs for the release process.
    version="6.0.0",
    description="""sil-typing: Common type annotations for sila python packages""",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="The Sila Foundation",
    author_email="snakecharmers@sila.org",
    url="https://github.com/sila-chain/sil-typing",
    include_package_data=True,
    install_requires=[
        "typing_extensions>=4.5.0",
    ],
    python_requires=">=3.10, <4",
    extras_require=extras_require,
    py_modules=["sil_typing"],
    zip_safe=False,
    keywords="sila",
    packages=find_packages(exclude=["scripts", "scripts.*", "tests", "tests.*"]),
    package_data={"sil_typing": ["py.typed"]},
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Natural Language :: English",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3.14",
    ],
)
