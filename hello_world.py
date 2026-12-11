"""hello world —— 升级版"""


def hello(name: str = "world") -> str:
    return f"hello {name}"


def box(text: str) -> str:
    """把文字装进一个 ASCII 框里"""
    width = len(text) + 4
    border = "+" + "-" * (width - 2) + "+"
    return f"{border}\n|  {text}  |\n{border}"


if __name__ == "__main__":
    print(box(hello()))
    print("今天是学习 Git 的一天，继续保持11！🚀")
