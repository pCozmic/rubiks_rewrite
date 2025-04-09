import math
from typing import List, Tuple

def cycle(input_list, indices):
    """
    Cycles the elements in a list at the given indices.

    Args:
        input_list (list): The list to be modified.
        indices (list): A list of indices to cycle.

    Returns:
        list: The modified list with cycled elements.
    """
    if not indices:
        return input_list

    temp = input_list[indices[0]]
    for i in range(len(indices) - 1):
        input_list[indices[i]] = input_list[indices[i+1]]
    input_list[indices[-1]] = temp
    return input_list



# --- Configuration ---
N_SLOTS = 12 # Total number of slots (indexed 0 to n-1)
K_OBJECTS = 4 # Number of identical objects to place

# Pre-calculate total combinations if needed (optional)
TOTAL_COMBINATIONS = math.comb(N_SLOTS, K_OBJECTS) # 12 choose 4 = 495

combinations = math.comb

# --- Ranking: Combination -> Index ---
def combination_to_index(combo: List[int]) -> int:
    """
    Calculates the lexicographical index (rank) of a combination.

    Args:
        combo: A list or tuple of k object indices (slots), sorted in
               *ascending* order (e.g., [2, 5, 8, 11]).
               Indices must be between 0 and n-1.

    Returns:
        The unique index (0 to C(n, k) - 1) corresponding to the combination.

    Raises:
        ValueError: If the combination is invalid (wrong size, duplicate values,
                    out of range indices, not sorted).
    """
    if len(combo) != K_OBJECTS:
        raise ValueError(f"Combination must have exactly {K_OBJECTS} elements.")
    if len(set(combo)) != K_OBJECTS:
         raise ValueError("Combination indices must be unique.")
    if not all(0 <= c < N_SLOTS for c in combo):
         raise ValueError(f"Combination indices must be between 0 and {N_SLOTS-1}.")
    # Check if sorted ascendingly
    if combo != sorted(combo):
         raise ValueError("Combination must be sorted in ascending order.")


    # Formula requires descending order for calculation
    combo_desc = sorted(combo, reverse=True) # e.g., [11, 8, 5, 2]
    c_k, c_k_minus_1, c_2, c_1 = combo_desc # Unpack for clarity (k=4)

    index = 0
    # C(c_k, k)   -> C(c_4, 4)
    index += combinations(combo_desc[0], K_OBJECTS)
    # C(c_k-1, k-1) -> C(c_3, 3)
    index += combinations(combo_desc[1], K_OBJECTS - 1)
    # C(c_k-2, k-2) -> C(c_2, 2)
    index += combinations(combo_desc[2], K_OBJECTS - 2)
    # C(c_1, 1)     -> C(c_1, 1)
    index += combinations(combo_desc[3], K_OBJECTS - 3) # K_OBJECTS - 3 = 1


    return index

# --- Unranking: Index -> Combination ---
def index_to_combination(index: int) -> List[int]:
    """
    Calculates the combination corresponding to a given index.

    Args:
        index: The unique index (0 to C(n, k) - 1).

    Returns:
        A list containing the k object indices (slots), sorted in
        ascending order.

    Raises:
        ValueError: If the index is out of the valid range.
    """
    if not (0 <= index < TOTAL_COMBINATIONS):
        raise ValueError(f"Index must be between 0 and {TOTAL_COMBINATIONS - 1}.")

    combination_desc = [] # Will store indices in descending order
    remaining_index = index
    last_c = N_SLOTS # Start searching from the highest possible index + 1

    # Find c_k, c_k-1, ..., c_1
    for k_i in range(K_OBJECTS, 0, -1): # k, k-1, ..., 1
        # Find the largest c such that C(c, k_i) <= remaining_index
        # Search downwards from the previous index found minus 1
        found_c = -1
        for c in range(last_c - 1, k_i - 2, -1): # Search from last_c-1 down to k_i-1
                                                  # k_i-1 is the smallest possible value for c_i
            comb_val = combinations(c, k_i)
            if comb_val <= remaining_index:
                found_c = c
                remaining_index -= comb_val
                combination_desc.append(found_c)
                last_c = found_c # Next search starts below this value
                break
        if found_c == -1:
             # This should ideally not happen if the input index is valid
             raise RuntimeError(f"Failed to find combination element for k_i={k_i}, index={index}")


    # The result is currently descending, reverse it for ascending convention
    return sorted(combination_desc) # Or combination_desc[::-1]

