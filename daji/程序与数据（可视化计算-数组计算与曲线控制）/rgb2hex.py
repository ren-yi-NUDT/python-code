
def rgb2hex(rgbcolor):
    r, g, b = rgbcolor
    return hex((r * 2**16) + (g * 2**8) + b)

# 以空格间隔的RGB三个数字
x = input()
# 根据空格间隔切分输入串，并转为三个数字
x = (int(e) for e in x.split(' '))
# 转换为十六进制格式
print(rgb2hex(x))
