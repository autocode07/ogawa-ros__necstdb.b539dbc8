from typing import List
import struct

import numpy


def get_struct_indices(fmt: List[str], endian: str = "") -> List[int]:
    """Calculate first indices of fields in byte string.

    Notes
    -----
    Padding at the end is not supported.
    """
    if not fmt:
        return []
    
    indices = [0]  # First field always starts at index 0
    current_pos = 0
    
    for i in range(len(fmt) - 1):  # Don't need to calculate for the last field
        # Calculate size of current field
        field_size = struct.calcsize(endian + fmt[i])
        current_pos += field_size
        indices.append(current_pos)
    
    return indices


def get_struct_sizes(fmt: List[str], endian: str = "") -> List[int]:
    indices = numpy.array(get_struct_indices(fmt, endian))
    return (indices[1:] - indices[:-1]).tolist()
