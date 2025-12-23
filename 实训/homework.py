''' 第一题 '''
def findmax():
    print("这是第一个题，你需要写三个数字")

    num1 = eval(input("请输入第一个数字:"))
    num2 = eval(input("请输入第二个数字:"))
    num3 = eval(input("请输入第三个数字:"))
    result = max(num1,num2,num3)
    print(f"最大的数字是{result}")
findmax()


'''第二题'''
def average():
    print('--------------------------------------------------------')
    print("这是第二道题")
    nums_input = input("请输入多个数字（用空格分隔）：").split(' ')
    if not nums_input:
        print("未输入任何数字！")
        return
    nums = []
    for s in nums_input:
        try:
            nums.append(float(s))
        except ValueError:
            print(f"跳过无效输入：{s}")
    if nums:
        avg = sum(nums) / len(nums)
        print(f"平均值：{avg:.2f}")
    else:
        print("无有效数字可计算！")
    print('--------------------------------------------------------')
average()



class Student:
    def __init__(self,name,age,score):
        self.name = name
        self.age = age
        self.score = score

    def is_pass(self):
        if(self.score>=60):
            print(f"{self.name}{self.score}分及格")
        else:
            print(f"{self.name}{self.score}分不及格")

stu1 = Student("小明",18,98)
stu2 = Student("艾坤",32,2.5)


stu1.is_pass()  
stu2.is_pass()  





content = "Python 基础编程考试，祝大家取得好成绩！"

with open("test.txt", "w", encoding="utf-8") as f:
    f.write(content)  # 将内容写入文件
    
with open("test.txt", "r", encoding="utf-8") as f:
    read_content = f.read()  # 读取文件全部内容
    print("读取到的文件内容：")
    print(read_content)
