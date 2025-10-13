import copy

# 浅拷贝
def use_shallow_copy():
    a=[1,2]
    b=[3,4]
    c=[a,b]
    d=copy.copy(c)
    print(id(c),id(d))
    a[0]=5
    print(f"c:{c},d:{d}")

def use_deep_copy():
    a = [1, 2]
    b = [3, 4]
    c = [a, b]
    d = copy.deepcopy(c)
    print(id(c),id(d))
    a[0]=5
    print(f"c:{c},d:{d}")

if __name__ == '__main__':
    use_shallow_copy()
    print("-"*50)
    use_deep_copy()