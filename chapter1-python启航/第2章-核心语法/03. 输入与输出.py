"""
input语句（函数）的功能就是获取键盘输入的数据，具体的用法为：s = input(提示信息)
print语句（函数）的功能就是将数据输出到控制台，具体语法为：print(数据...)
"""
name = input("请输入您的姓名: ")
age = input("请输入您的年龄: ")
print(type(age))  # str
print(f"您的姓名是 {name} , 年龄为: {age}")


# 案例: 银行卡ATM取款
# 总金额
total = 10000

# 1. 输入密码
password = input("请输入您的银行卡密码: ")
print(f"密码正确, {password}")

# 2. 输入取款金额
num = input("请输入您的取款金额: ")

# 3. 计算余额并输出 --> num 转为 int类型 ---> int(..)
print(f"取款后银行卡余额为: {total - int(num)}")