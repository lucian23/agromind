
from setuptools import setup, find_packages

setup(
    name='agromind',
    version='1.0.0',
    description='Asistent digital pentru agricultura mica — InfoEducatie 2026',
    packages=find_packages(),
    install_requires=['ttkbootstrap>=1.10', 'Pillow>=10.0'],
    python_requires='>=3.11',
    entry_points={'console_scripts': ['agromind=agromind.main:main']},
)
