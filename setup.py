# setup.py
from setuptools import setup, Extension
from Cython.Build import cythonize
import numpy # Needed for include dirs if using numpy in wrappers

# Define optimization flags (adjust based on your compiler/platform)
# -O3: Standard high optimization
# -march=native: Optimize for the specific CPU compiling (less portable binary!)
# -ffast-math: Can break IEEE 754 compliance, use with caution if needed
compile_args = ["-O3"]
# uncomment for potentially more speed, but less portability:
# import platform
# if platform.system() == "Linux" or platform.system() == "Darwin":
#      compile_args.append("-march=native")
# elif platform.system() == "Windows":
#      compile_args.append("/arch:AVX2") # Example for MSVC, adjust based on CPU

link_args = []

extensions = [
    Extension(
        "utils",
        ["utils.pyx"],
        extra_compile_args=compile_args,
        extra_link_args=link_args,
        # Add numpy includes if your wrappers use numpy
        include_dirs=[numpy.get_include()]
    ),
]

setup(
    ext_modules = cythonize(
        extensions,
        compiler_directives={
            'language_level' : "3",
            'boundscheck': False,  # Disable bounds checking
            'wraparound': False,   # Disable negative indexing
            'cdivision': True,     # Use C division (faster, diff behavior for neg ints)
            'nonecheck': False,    # Disable checking for None on object access
            'infer_types': True,   # Allow more type inference (can sometimes help)
            # 'profile': False,    # Disable profiling hooks
        },
        # annotate=True # Generate HTML annotation file (useful for debugging perf)
    )
)