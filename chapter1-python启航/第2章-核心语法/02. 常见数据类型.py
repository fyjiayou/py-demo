"""
python中常见的基础数据类型：
  int：整数
  float：浮点数
  str：字符串
  bool：布尔，布尔类型。Ture | False
  NoneType：空值，表示空或无值，仅包含一个值None

如何查看数据的实际类型？
  type(...)
  isinstance(...)
"""
print("Hello")
print(type("Hello"))  # str

print(type(10))  # int
print(type(3.14))  # float
print(type(True))  # bool
print(type(False))  # bool
print(type(None))  # NoneType

num = -100
print(type(num))  # int

# isinstance(数据, 类型) --> bool值 --> 判定数据是否是指定的类型, 如果是: True, 否则: False
print(isinstance(num, int))  # True
print(isinstance(num, float))  # False
print(isinstance(num, bool))  # False

print(
    "=========================================================================================================================")

"""
字符串
字符串的三种定义方式：
  1.双引号定义 
    s1 = "hello"
  2.单引号定义
    s2 = 'hi'
  3.三引号定义
字符串的使用原则?
  单引号 与 双引号是等效的，项目中保持一种写法即可。
  三引号：多行字符串等场景
"""
# 定义字符串的三种方式
# 双引号定义
s1 = "Hello"
# 单引号定义
s2 = 'Python'
# 三引号定义 (多行字符串)
s3 = """
Hello:
    欢迎大家进入到Python课程的学习!
    大家记得一键三连哦 ~
"""
print(type(s3))

"""
转义字符
\' （单引号）、\" （双引号）、\n （换行符）、\t （制表符）
"""
# 尝试定义字符串 ---> It's very good
# msg = 'It's very good'  # 报错

# 方式1
msg2 = "It's very good"
# 方式2
msg3 = 'It\'s very good'

print("\t欢迎大家进入到Python课程的学习!\n\t大家记得一键三连哦 ~")  # \n 换行   \t  按了Tab缩进

print(
    "=========================================================================================================================")

"""
字符串拼接：很多时候，我们需要将多个字符串拼接起来，可以直接使用（+）进行拼接
"""
msg1 = "人生苦短"
msg2 = "我用Python"
print("龟叔说: " + msg1 + " , " + msg2)

# 案例: ---> str(int数字) ---> 将int类型的数字转为字符串
name = "涛哥"
age = 18
pro = "软件工程"
hobby = "Python、Java"
print("大家好, 我是" + name + ", 今年" + str(age) + "岁, 学习的专业是" + pro + ", 爱好 " + hobby)

print(
    "=========================================================================================================================")

"""
字符串格式化：
  方式1：通过 %占位符 的形式完成字符串和变量的快速拼接
  方式2：f"内容{变量/表达式}" 的形式来完成快速格式化（推荐）
"""
# 字符串格式化 --> 方式一:  %s 占位符
name = "涛哥"
age = 18
pro = "软件工程"
hobby = "Python、Java"
print("大家好, 我是 %s , 今年 %s 岁, 学习的专业是 %s , 爱好 %s" % (name, age, pro, hobby))

# 字符串格式化 --> 方式二:  f".. {变量名/表达式} .."
name = "涛哥"
age = 18
pro = "软件工程"
hobby = "Python、Java"
print(f"大家好, 我是 {name} , 今年 {age} 岁, 学习的专业是 {pro} , 爱好 {hobby}")
