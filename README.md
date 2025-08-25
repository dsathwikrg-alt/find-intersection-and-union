# find-intersection-and-union
Write a code that finds both Intersection and Union of given Lists or Sets

Second Implementation:

import ast
from typing import List, Any

def union_ordered(a: List[Any], b: List[Any]) -> List[Any]:
    """Unique elements, keeping first appearance order across a then b."""
    out: List[Any] = []
    seen = set()
    for x in a:
        if x not in seen:
            out.append(x)
            seen.add(x)
    for x in b:
        if x not in seen:
            out.append(x)
            seen.add(x)
    return out

def intersection_ordered(a: List[Any], b: List[Any]) -> List[Any]:
    """Unique elements that appear in both, ordered by first appearance in a."""
    out: List[Any] = []
    seen = set()
    bset = set(b)
    for x in a:
        if x in bset and x not in seen:
            out.append(x)
            seen.add(x)
    return out

def main():
    user_input_1 = input("Enter the List 1 elements (e.g. [1,2,1,3]): ")
    user_input_2 = input("Enter the List 2 elements (e.g. [4,2,3]): ")
    list1 = ast.literal_eval(user_input_1)
    list2 = ast.literal_eval(user_input_2)

    uni = union_ordered(list1, list2)
    inter = intersection_ordered(list1, list2)

    print(f"Union: {uni}")
    print(f"Intersection: {inter}")

if __name__ == "__main__":
    main()