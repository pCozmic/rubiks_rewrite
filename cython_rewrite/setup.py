from setuptools import setup, Extension
from Cython.Build import cythonize
import os


# Define the extension module
extensions = [
    Extension(
        name="cube",  # Import name in Python
        sources=["cube.pyx"],  # The .pxd file is automatically included
    ),
    Extension(
        name="coord_util",  # Import name in Python
        sources=["coord_util.pyx"],  # The .pxd file is automatically included
    ),
    
   
]

# Setup configuration
setup(
    name="cube",
    version="0.1.0",
    ext_modules=cythonize(extensions, language_level="3"),
    # Add other metadata as needed
    author="Your Name",
    description="A Cython extension module named cube",
)