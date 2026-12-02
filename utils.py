# utils.py - helper functions

def fmt_money(n):
    s = "%.2f" % n
    s = "$" + s
    while len(s) < 10:
        s = " " + s
    return s


def fmt_money2(n):
    # same as fmt_money but no padding
    s = "%.2f" % n
    s = "$" + s
    return s


def pad(s, n):
    while len(s) < n:
        s = s + " "
    return s


def calc_tax(amt):
    # 7.875% Minneapolis sales tax
    return round(amt * 0.07875, 2)


def calc_tax_old(amt):
    # old rate, keep just in case
    return round(amt * 0.07775, 2)


# def calc_fee(t, lot, months):
#     if t == "S":
#         return 40 * months
#     else:
#         return 55 * months


def old_calc_fee(t, months):
    if t == "S":
        return 40 * months
    return 55 * months
