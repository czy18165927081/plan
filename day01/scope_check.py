"""D1-3 作用域基础检查：5 个独立小例子。

用法：先不看资料，在每个例子的「预测」处手写输出，再运行本脚本核对。
说明：AI 代做版本保留预测占位符，不伪造本人预测。
"""

GLOBAL_VALUE = 100
counter = 0
shared_name = "全局名"


def example_1_read_global():
    """① 函数内只读全局变量。"""
    # 预测：________________________（本人先填）
    def read_global():
        return GLOBAL_VALUE

    print("例1 只读全局:", read_global())


def example_2_assign_local():
    """② 函数内赋值创建局部变量。"""
    value = "全局"
    # 预测：________________________（本人先填）
    def assign_local():
        value = "局部"
        return value

    print("例2 赋值建局部:", assign_local(), value)


def example_3_global_keyword():
    """③ 用 global 修改全局变量。"""
    # 预测：________________________（本人先填）
    def bump():
        global counter
        counter += 1
        return counter

    print("例3 global 修改:", bump(), bump(), counter)


def example_4_unbound_local():
    """④ 函数内先使用后赋值触发 UnboundLocalError。"""
    value = "全局"
    # 预测：________________________（本人先填）
    def bad_order():
        print("读取 value =", value)
        value = "局部"
        return value

    try:
        bad_order()
    except UnboundLocalError as exc:
        print("例4 UnboundLocalError:", type(exc).__name__, exc)


def example_5_shadow():
    """⑤ 同名局部变量遮蔽全局变量。"""
    # 预测：________________________（本人先填）
    def shadow():
        shared_name = "局部名"
        return shared_name

    print("例5 遮蔽:", shadow(), shared_name)


if __name__ == "__main__":
    example_1_read_global()
    example_2_assign_local()
    example_3_global_keyword()
    example_4_unbound_local()
    example_5_shadow()
