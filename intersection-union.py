import ast
from typing import List, Any


def union_list(input_list_1: List[Any], input_list_2: List[Any]) -> List[Any]:

    union_list: List[Any] = []
    concatenated_list: List[Any] =[]
    concatenated_list = input_list_1 + input_list_2
    i=0

    while i < len(concatenated_list):
        if union_list.__contains__(concatenated_list[i]):
            i +=1
        else:
            union_list.append(concatenated_list[i])
            i +=1

    return union_list

# Implement using sets preserving order::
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

def intersection_list(input_list_1: List[Any], input_list_2: List[Any]) -> List[Any]:

    intersection_list: List[Any] = []

    for i in range(0, len(input_list_1)):
        for j in range(0, len(input_list_2)):

            if input_list_1[i] == input_list_2[j]:
                if intersection_list.__contains__(input_list_2[j]):
                    continue
                else:
                    intersection_list.append(input_list_2[j])

    return intersection_list

# Implement using sets preserving order::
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

    user_input_1 = input("Enter the List 1 elements :")

    user_input_2 = input("Enter the List 2 elements :")

    input_list_1 = ast.literal_eval(user_input_1)

    input_list_2 = ast.literal_eval(user_input_2)

    union_list_result = union_list(input_list_1, input_list_2)

    intersection_list_result = intersection_list(input_list_1, input_list_2)

    union_order_list_result = union_ordered(input_list_1, input_list_2)

    intersection_order_list_result = intersection_ordered(input_list_1, input_list_2)

    print(f'The union of the List 1 {input_list_1} and List 2 {input_list_2} is {union_list_result}')

    print(f'The intersection of the List 1 {input_list_1} and List 2 {input_list_2} is {intersection_list_result}')

    print(f'The UNION ORDERED of the List 1 {input_list_1} and List 2 {input_list_2} is {union_order_list_result}')

    print(f'The INTERSECTION ORDERED of the List 1 {input_list_1} and List 2 {input_list_2} is {intersection_order_list_result}')

if __name__ == '__main__':
    main()    






