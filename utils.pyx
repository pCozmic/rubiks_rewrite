# distutils: language = c
# cython: language_level=3
# cython: boundscheck=False
# cython: wraparound=False
# cython: cdivision=True

import numpy as np
cimport numpy as np  # Import the C-level NumPy API
import cython

import math # Keep using Python's math.comb for simplicity, can be replaced later if needed

# --- Configuration ---
# Use cdef for module-level constants if they are simple C types
cdef int N_SLOTS = 12 # Total number of slots (indexed 0 to n-1)
cdef int K_OBJECTS = 4 # Number of identical objects to place

# Keep using Python's math.comb function directly
# If performance critical, a C implementation could be added
combinations = math.comb

# Pre-calculate total combinations (optional, but useful for validation)
TOTAL_COMBINATIONS = combinations(N_SLOTS, K_OBJECTS) # 12 choose 4 = 495


# --- Helper Function: cycle ---
# Use cpdef for functions callable from Python and C
# Use memoryviews for efficient access to NumPy array data
cpdef void cycle(np.ndarray input_array, np.ndarray[np.int32_t, ndim=1] indices):
    """
    Cycles the elements in a NumPy array at the given indices (in-place).
    The input array is modified directly.

    Args:
        input_array (np.ndarray): The NumPy array to be modified. Can be of any dtype.
        indices (np.ndarray[np.int64_t, ndim=1]): A 1D NumPy array of int64 indices to cycle.

    Returns:
        None: This function modifies the input_array in-place.
    """
    cdef Py_ssize_t n_indices = indices.shape[0]
    cdef Py_ssize_t i
    cdef object temp_val # Use object type to hold any dtype temporarily

    if n_indices <= 1: # No cycle needed for 0 or 1 index
        return # Just return None (implicitly void in C)

    # Use standard NumPy indexing for maximum dtype compatibility
    # Store the first element to be cycled
    temp_val = input_array[indices[0]]

    # Shift elements
    for i in range(n_indices - 1):
        input_array[indices[i]] = input_array[indices[i+1]]

    # Place the stored element at the end of the cycle
    input_array[indices[n_indices - 1]] = temp_val


# --- Ranking: Combination -> Index ---
@cython.ccall
cpdef int combination_to_index(np.ndarray[np.int64_t, ndim=1] combo):
    """
    Calculates the lexicographical index (rank) of a combination.

    Args:
        combo (np.ndarray[np.int64_t, ndim=1]): A 1D NumPy array of k int64
               object indices (slots), sorted in *ascending* order
               (e.g., np.array([2, 5, 8, 11])).
               Indices must be between 0 and n-1.

    Returns:
        int: The unique index (0 to C(n, k) - 1) corresponding to the combination.

    Raises:
        ValueError: If the combination is invalid (wrong size).
                    Note: Doesn't check sorted order, range, or duplicates for performance.
                           Assumes valid input based on documentation.
    """
    # Basic validation (can add more checks if needed)
    if combo.shape[0] != K_OBJECTS:
        raise ValueError(f"Combination array must have size {K_OBJECTS}, got {combo.shape[0]}")

    # Type combo elements explicitly for clarity within Cython if needed,
    # but direct access usually works fine with typed memoryviews or arrays.
    cdef long long c0, c1, c2, c3 # Use appropriate C integer type
    c0 = combo[0]
    c1 = combo[1]
    c2 = combo[2]
    c3 = combo[3]

    # --- Standard Lexicographical Ranking Formula ---
    # Index = Sum_{i=0}^{k-1} C(combo[i], i + 1)
    # For k=4: C(c0, 1) + C(c1, 2) + C(c2, 3) + C(c3, 4)
    # -------------------------------------------------
    # NOTE: The Python code provided used a *different* formula:
    # Index = C(c3, 4) + C(c2, 3) + C(c1, 2) + C(c0, 1) ? No, it was:
    # index += combinations(combo[3], K_OBJECTS)     # C(c3, 4)
    # index += combinations(combo[2], K_OBJECTS - 1) # C(c2, 3)
    # index += combinations(combo[1], K_OBJECTS - 2) # C(c1, 2)
    # index += combinations(combo[0], K_OBJECTS - 3) # C(c0, 1)
    # This seems correct for the 'combinadic' representation mapping. Let's stick to it.

    cdef int index = 0 # Use C int for the result

    # Call Python's math.comb - conversion from C long long to Python int is automatic
    # Ensure values passed are within valid range for combinations function
    # (math.comb handles c < k returning 0)
    index += combinations(c3, K_OBJECTS)
    index += combinations(c2, K_OBJECTS - 1)
    index += combinations(c1, K_OBJECTS - 2)
    index += combinations(c0, K_OBJECTS - 3)

    return index

# --- Unranking: Index -> Combination ---
@cython.ccall
cpdef np.ndarray index_to_combination(int index):
    """
    Calculates the combination corresponding to a given index.

    Args:
        index (int): The unique index (0 to C(n, k) - 1).

    Returns:
        np.ndarray[np.int64_t, ndim=1]: A 1D NumPy array containing the k
               object indices (slots) as int64, sorted in ascending order.

    Raises:
        ValueError: If the index is out of the valid range [0, TOTAL_COMBINATIONS).
        RuntimeError: If the internal logic fails to find a combination element.
    """
    if not (0 <= index < TOTAL_COMBINATIONS):
        raise ValueError(f"Index {index} is out of the valid range [0, {TOTAL_COMBINATIONS})")

    # Create the result NumPy array directly with the correct dtype and size
    # We build it in descending order first, like the original Python code
    cdef np.ndarray[np.int64_t, ndim=1] combination_desc_arr
    combination_desc_arr = np.empty(K_OBJECTS, dtype=np.int64)

    # C type declarations for loop variables and intermediate values
    cdef int remaining_index = index
    cdef int last_c = N_SLOTS  # Start searching from the highest possible value + 1
    cdef int k_i, c, found_c
    cdef long long comb_val # Use long long for potentially large combination values
    cdef Py_ssize_t combo_write_idx = 0 # Index for writing into combination_desc_arr

    # Find c_k, c_k-1, ..., c_1 (indices stored descending)
    # Corresponds to finding elements c_{k-1}, c_{k-2}, ..., c_0 in ascending combo
    # The loop calculates elements based on the 'combinadic' representation
    for k_i in range(K_OBJECTS, 0, -1): # k_i goes from K_OBJECTS down to 1
        found_c = -1
        # Search downwards for the largest c such that C(c, k_i) <= remaining_index
        # Smallest possible value for c is k_i - 1
        for c in range(last_c - 1, k_i - 2, -1):
            # Optimization: if c < k_i, combinations(c, k_i) is 0.
            # math.comb handles this, but explicit check avoids call.
            if c < k_i:
                # Since we are searching downwards, all subsequent c will also be < k_i
                # However, the required c might be k_i - 1, where C(k_i-1, k_i) = 0.
                # Let math.comb handle c < k_i case for simplicity unless performance critical.
                pass # Or continue if sure it's not needed

            comb_val = combinations(c, k_i)
            if comb_val <= remaining_index:
                found_c = c
                remaining_index -= comb_val
                combination_desc_arr[combo_write_idx] = found_c # Store descending
                combo_write_idx += 1
                last_c = found_c # Next search starts below this value
                break # Found the element for this k_i

        if found_c == -1:
             # This should not happen if the input index is valid and logic is correct
             raise RuntimeError(f"Internal error: Failed to find combination element for k_i={k_i}, index={index}")

    # The array `combination_desc_arr` now holds the combination elements
    # in descending order (c_{k-1}, c_{k-2}, ..., c_0).
    # Return the array reversed to get ascending order (c_0, c_1, ..., c_{k-1}).
    # Slicing [::-1] creates a reversed *view*. This is efficient.
    return combination_desc_arr[::-1]

# --- Initialization ---
# This function is needed to ensure NumPy C API is initialized correctly
# when the module is imported.
np.import_array()