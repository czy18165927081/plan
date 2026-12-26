# -*- coding: utf-8 -*-
"""D3-4 计数器与状态保存函数（6 例，真实运行输出见 counter_state.out）。"""


def case_01_nonlocal_counter():
    """案例 1：nonlocal 计数器。"""
    def make_counter():
        count = 0
        def next_count():
            nonlocal count
            count += 1
            return count
        return next_count

    c = make_counter()
    print("案例 1 计数:", c(), c(), c())


def case_02_independent_instances():
    """案例 2：每次调用工厂都产生独立状态。"""
    def make_counter():
        count = 0
        def next_count():
            nonlocal count
            count += 1
            return count
        return next_count

    c1 = make_counter()
    c2 = make_counter()
    print("案例 2 c1:", c1(), c1())
    print("案例 2 c2:", c2())


def case_03_configurable_counter():
    """案例 3：带初值、步长与 reset 的计数器工厂。"""
    def make_counter(start=0, step=1):
        count = start
        def next_count():
            nonlocal count
            count += step
            return count
        def reset():
            nonlocal count
            count = start
        def current():
            return count
        return next_count, reset, current

    nxt, reset, current = make_counter(10, 5)
    print("案例 3 三次递增:", nxt(), nxt(), nxt())
    print("案例 3 当前值:", current())
    reset()
    print("案例 3 重置后:", nxt(), current())


def case_04_accumulator():
    """案例 4：累加器，同时保存总和与历史记录。"""
    def make_accumulator():
        total = 0
        history = []
        def add(value):
            nonlocal total
            total += value
            history.append(value)
            return total
        def snapshot():
            return total, list(history)
        return add, snapshot

    add, snapshot = make_accumulator()
    print("案例 4 累加:", add(3), add(5), add(2))
    print("案例 4 快照:", snapshot())


def case_05_stateful_cache():
    """案例 5：状态保存函数——带记忆的平方缓存。"""
    def make_square_cache():
        cache = {}
        def square(x):
            if x not in cache:
                print("案例 5 计算:", x)
                cache[x] = x * x
            return cache[x]
        def keys():
            return sorted(cache)
        return square, keys

    square, keys = make_square_cache()
    print("案例 5 结果:", square(4), square(4), square(6))
    print("案例 5 缓存键:", keys())


def case_06_rebind_vs_mutate_in_closure():
    """案例 6：闭包内原地改列表无需 nonlocal，重绑定则需要。"""
    def make_collector():
        items = []
        def append_only(x):
            items.append(x)
            return items
        def rebind(x):
            nonlocal items
            items = items + [x]
            return items
        return append_only, rebind

    append_only, rebind = make_collector()
    print("案例 6 append_only:", append_only(1))
    print("案例 6 rebind:", rebind(2))


if __name__ == "__main__":
    case_01_nonlocal_counter()
    case_02_independent_instances()
    case_03_configurable_counter()
    case_04_accumulator()
    case_05_stateful_cache()
    case_06_rebind_vs_mutate_in_closure()
