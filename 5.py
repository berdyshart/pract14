def amount_of_relatives(name: str, tree: dict) -> int:
    '''
    Function, evaluating the amount of relatives using recursion.
    :param name: name of parent
    :param tree: dictionary of relatives
    :return: the amount of relatives
    '''
    children = [data for data in tree.items() if data[1] == name]

    if len(children) == 0:
        return 0

    return len(children) + \
        sum([amount_of_relatives(child[0], tree) for child in children])


if __name__ == '__main__':

    relatives_amount = int(input())
    relatives_tree = dict()

    for _ in range(relatives_amount):
        line = input().strip().split()

        relatives_tree[line[1]] = line[0]

    name = input()

    print(amount_of_relatives(name, relatives_tree))
