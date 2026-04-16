from setuptools import setup

setup(
    package_dir={'': 'src'},
    install_requires=[
        'httpx==0.28.1',
        'pydantic==2.13.1',
    ],
)
