# print('holle world')
# print('----------------------')
# print('################')
# print('#  白日依山尽  #')
# print('#  黄河入海流  #')
# print('#  欲穷千里目  #')
# print('#  更上一层楼  #')
# print('################')
# print('-----------------------')

# num=20.1
# num+=50
# print(num)
# print('------------------------')
# print(type(num))
# print(isinstance(num,float))
# print('------------------------')
# #"""可换行
# print("""
#       我是刘洋
#       啊哈哈哈哈
#       """)
# #转义 \'\"\n\t(\t就是Tab按键)
# msg = '\'你好\n我好\n\t大家好'
# print(msg)

# print('-------------------------')
# #占位符
# s1='成功'
# s2="很"
# print('这次学占位符是%s的'%s1)
# print('这次学python是%s%s的'%(s2,s1))
# print(f'这次学占位符是{s1}的')
# print('-------------------------')

#获取键盘输入的信息
# msg1=input("请输入是成功的吗")
# print(f'那肯定是{msg1}的啊')

##字符串操作
# s='hello-world'
# print(s.find('a'))
# print(s.count('l'))
# S=s.upper()
# ss=S.lower()
# print(ss)
# sss=s.split('-')
# print(type(sss))
# print(sss[0])
# ssss=s.strip('h')
# print(ssss)
# sssss=s.replace('-','_')
# print(sssss)
# print(s.startswith('h'))
# print(s.endswith('h'))

# emill= str(input('请输入邮箱号'))
# if emill.find('.')==-1 or emill.find('@')==-1:
#     print('请重新输入')
# else:
#     print('格式正确')

# emill= str(input('请输入邮箱号'))
# if emill.count('.')<1 or emill.count('@')<1:
#     print('请重新输入')
# else:
#     print('格式正确')

# emill= str(input('请输入邮箱号'))
# if emill.count('.')<1 or '@' not in emill:
#     print('请重新输入')
# else:
#     print('格式正确')
# mag1='黄山落叶松叶落山黄'
# mag2='上海自来水来自海上'
# a = len(mag1)//2
# if mag1[0:a:1] == mag1[-1:-a-1:-1]:
#     print('为回文')

# mag1=input('请输入小写字母')
# mag2=mag1[::-1].upper()
# list1=[]
# list1.append(mag2)
# for i in list1:
#     print(i)
#元组
# mag1=(10,) #单元素元组 元素后要加，
# mag2=() #这是空元组
# mag3=(10,80,95,99,66,44)
# print(mag3.count(95))#数量
# print(mag3.index(95))#位置
# #组包与解包
# tuple1=10,20,30,50,60,41,303
# # 擅用* *表示归纳
# s1,*s2=mag3
# print(s2)
##集合
set1={5,5,2,6,8,4,5,3,63,9,7,1}
# print(set1)
set2=set() #定义空集合
# set1.add(99)
# print(set1)
# set1.remove(99)
# print(set1)
# s1=set1.pop()
# print(s1)
# print(set1)
# set2.clear()
# print(set2)
# print(set1.difference(set2))
# print(set1.intersection(set2))
#并集|
##集合推导式

# set3={i for i in set1 if i in set2} #前面为要往集合中添加的元素 重要！！！


##函数
# def out_line():
#     print('------------------------------')
# out_line()
##return返回值，出现在定义的尾部
# def circle_area(r):
#     area=3.14*r*r
#     return area
# c_area = circle_area(10)
# print(c_area)

##可以返回多个返回值 中间用，连接 多个返回值用元组表示
# def circle_area_len(r):
#     return 3.14 * r * r,2 * 3.14 * r
# al = circle_area_len(10)
# print(al)
##round保留小数,保留1位小数round(a,1)
# def circle_area_len(r):
#     return round(3.14 * r * r,1),round(2 * 3.14 * r,1)
# al = circle_area_len(10)
# print(al)


## 函数的说明文档规范 先功能 再param(参数) 最后return(返回值)
# def circle_area_len(r):
#     '''
#     该函数用于根据圆的半径，计算圆的面积和周长
#     :param r:元的半径
#     :return:圆的面积 ，圆的周长
#     '''
#     return 3.14 * r * r,2 * 3.14 * r

# al = circle_area_len(10)
# print(al)

##函数的嵌套调用 *** 夯 栈结构 后进先出 last in first out
# def function_a():
#     print('a ... before')
#     function_b()
#     print('a ... after')

# def function_b():
#     print('b ... before')
#     function_c()
#     print('b ... after')

# def function_c():
#     print('c ...')

# function_a()

##global 在函数中使用全局变量 并可以在函数内部对全局变量进行修改
# num1 = 1
# def fun1():
#     global num1
#     num1 = 100
#     return num1
# fun1()
# print(num1)

# num2 = 1
# def fun2():
#     num2 = 100
#     return num2
# fun2()
# print(num2)
##global函数平时不要用 主要用于程序的状态、配置、计数器

##传参方式 一.位置参数  二.关键字参数  三.位置参数+关键字参数（只能位置在前，关键字在后）

##默认参数 为参数设置默认值，直接在定义时给赋值
# def fun3(r=2):
#     return r
# r=fun3()
# print(r)
# r=fun3(5)
# print(r)
##当输入的参数不确定时 使用不定长参数（可变参数）前面加个* 依旧封进元组
# def calc_data(*args):
#     a=args
#     return a
# data = calc_data(10,20,30)
# print(data)