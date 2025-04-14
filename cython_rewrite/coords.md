need to figure out how to convert the ep, cp and msp coords to a single value

we know that we can get the parity from the factoradic representation of a permutation

this means we can get a list of even msp coordinates, and odd msp coordinates.
so we can construct a lookup 
odd -> [0, ..., 11]
even -> [0, ..., 11]




then the way to go from coords to index would be the following:
if ep parity == cp parity:
    use even[msp]
else:
    use odd[msp]

to get from an index to coords we would do:
    get ep, cp, msp_reduce
    if ep parity == cp parity:
        msp = indexof(msp_reduce, even)
    else:
        msp = indexof(msp_reduce, odd)

to avoid having to use indexof we can just create a new lookup table inverse to the others
namely, 
msp_expand_odd = [expanded_0, expanded_1, expanded_2, ....]