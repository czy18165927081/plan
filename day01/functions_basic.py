"""D1-2 函数定义与参数独立练习模块。

包含：位置/关键字/默认值参数、*args、**kwargs、实参解包、
可变默认参数陷阱复现与修复。可直接导入或在命令行运行。
"""

DEFAULT_GREETING = "你好"


def add(a, b=0):
    """返回两个数之和，b 默认为 0。"""
    return a + b


def greet(name, greeting=DEFAULT_GREETING):
    """返回一句问候语。"""
    return f"{greeting}，{name}"


def sum_all(*args):
    """求任意个数之和。"""
    total = 0
    for item in args:
        total += item
    return total


def show_info(**kwargs):
    """打印并返回一个字典的键值。"""
    for key, value in kwargs.items():
        print(f"  {key}: {value}")
    return kwargs


def append_item_trap(x, bucket=[]):
    """复现可变默认参数陷阱：bucket 在多次调用间共享同一个列表。"""
    bucket.append(x)
    return bucket


def append_item(x, bucket=None):
    """安全版本：默认值改为 None，每次调用按需新建列表。"""
    if bucket is None:
        bucket = []
    bucket.append(x)
    return bucket


if __name__ == "__main__":
    print("== 1. 位置参数与关键字参数 ==")
    print("add(2, 3) =", add(2, 3))
    print("add(2) =", add(2))
    print("add(a=2, b=3) =", add(a=2, b=3))
    print("greet('蔡宗耀') =", greet("蔡宗耀"))
    print("greet('蔡宗耀', greeting='早上好') =", greet("蔡宗耀", greeting="早上好"))

    print("== 2. 可变参数 ==")
    print("sum_all(1, 2, 3, 4) =", sum_all(1, 2, 3, 4))
    print("sum_all() =", sum_all())
    print("show_info(name='蔡宗耀', stage=1):")
    show_info(name="蔡宗耀", stage=1)

    print("== 3. 实参解包 ==")
    pair = [10, 20]
    info = {"name": "蔡宗耀", "stage": 1}
    print("add(*pair) =", add(*pair))
    print("show_info(**info):")
    show_info(**info)

    print("== 4. 可变默认参数陷阱与修复 ==")
    trap_a = append_item_trap(1)
    trap_b = append_item_trap(2)
    print("trap_a =", trap_a, "trap_b =", trap_b, "同一对象:", trap_a is trap_b)
    safe_a = append_item(1)
    safe_b = append_item(2)
    print("safe_a =", safe_a, "safe_b =", safe_b, "同一对象:", safe_a is safe_b)

    print("== 5. 三条结论 ==")
    print("1. 默认值参数在函数定义时求值一次，所以可变默认值会在调用间共享。")
    print("2. *args 接收位置参数为元组，**kwargs 接收关键字参数为字典；调用侧 * / ** 是解包。")
    print("3. return 产出函数返回值并结束函数，print 只是把内容输出到屏幕。")
