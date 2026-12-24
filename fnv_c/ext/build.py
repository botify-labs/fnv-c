import sys

from cffi import FFI

ffibuilder = FFI()

# PyPy has no limited API, but CFFI asks for it. On Windows, setuptools 84.2 then names
# the extension in a way PyPy can't import: https://github.com/pypa/setuptools/issues/5367
pypy_options = {"py_limited_api": False} if sys.implementation.name == "pypy" else {}

ffibuilder.cdef("""
    uint64_t fnv0_64(void *data, size_t len);
    uint32_t fnv0_32(void *data, size_t len);
    uint64_t fnv1_64(void *data, size_t len);
    uint32_t fnv1_32(void *data, size_t len);
    uint64_t fnv1a_64(void *data, size_t len);
    uint32_t fnv1a_32(void *data, size_t len);
""")
ffibuilder.set_source(
    "fnv_c.ext._fnv",
    """
    #include <stdint.h>
    #include <string.h>

    uint64_t fnv0_64(void *data, size_t len);
    uint32_t fnv0_32(void *data, size_t len);
    uint64_t fnv1_64(void *data, size_t len);
    uint32_t fnv1_32(void *data, size_t len);
    uint64_t fnv1a_64(void *data, size_t len);
    uint32_t fnv1a_32(void *data, size_t len);
""",
    sources=["fnv_c/ext/fnv.c"],
    **pypy_options,
)


if __name__ == "__main__":
    ffibuilder.compile(verbose=True)
