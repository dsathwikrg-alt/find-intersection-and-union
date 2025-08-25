# find-intersection-and-union
Write a code that finds both Intersection and Union of given Lists or Sets

Sets are unordered and deduplicated. So “order-preserving union/intersection” (what we did for lists) doesn’t apply.

If you switch to sets, you should use the built-in set operations:

# given
set1 = {1, 2, 1, 3}   # becomes {1, 2, 3}
set2 = {4, 2, 3}

# mathematical results (no order guaranteed)
union_set = set1 | set2              # {1, 2, 3, 4}
inter_set  = set1 & set2             # {2, 3}
diff_set   = set1 - set2             # {1}
symdiff    = set1 ^ set2             # {1, 4}


If you need order in the output, don’t rely on sets. Either:

keep your list logic (scan list1 + list2 with a seen set), or

compute the set result and then sort it for deterministic order:

sorted_union = sorted(set1 | set2)
sorted_inter = sorted(set1 & set2)


If you care about multiplicity (how many times items appear), sets won’t work; use collections.Counter (multiset) instead.

Note: sets only hold hashable elements (no inner lists/dicts).