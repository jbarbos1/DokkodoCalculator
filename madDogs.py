# from sympy import symbols, sin, pi
# from sympy.plotting import plot_polar
import Dokkodo


# theta = symbols('theta')
# r = 1 + sin(5 * theta)
#
# # plot_polar(r, (theta, 0, 2* pi))
#
# a = 7
# b = 3
# a, b = b, a


# print(f'{a} is a, {b} is b')

# class Count:
#     def __init__(self, count=0):
#         self.count = count
#
#
# def main():
#     c = Count()
#     times = 0
#     for i in range(100):
#         increment(c, times)
#     print("Count is", c.count)
#     print("times is", times)
#
#
# def increment(c, times):
#     c.count += 1
#     times += 1


# main()

class Count:
    def __init__(self, count=0):
        self.count = count


def main():
    c = Count()
    n = 1
    m(c, n)

    print(f'Count is {c.count}')
    print(f'n is {n}')


def m(c, n):
    c = Count(5)
    n = 3
    return n

marthaMay = Dokkodo.Samurai('Honda', 'unknown', 'unknown')

musashi = Dokkodo.Samurai('miyamoto musashi', 'legendary', 'legendary')
# musashi = Samurai('miyamoto musashi', 'legendary', 'legendary')

Dokkodo.Calculator()

