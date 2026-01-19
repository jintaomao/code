import time
from collections import deque

#参数默认值的设置，变量函数的命名，len函数用一个变量去改变
def calculate_josephusring_survivor_list(total_persons , interval , start_index=0 , direction="CLOCKWISE"):

    """输入验证"""
    if total_persons <= 0:
       return print("total_persons is error")
    if interval <= 0:
       return print("interval is error")
    if start_index < 0 or (start_index+1) > total_persons:
       return print("start_index is error") 
   
    """创建人员列表"""
    total_persons_name = list(range(total_persons))#不包括n+1
    kick_order_list = []#存放被删除人员的序列

    if direction == "ANTI_CLOCKWISE":
         total_persons_name.reverse()
         print(total_persons_name)
         start_index = total_persons-1-start_index
        
    """列表的值代表人员的编号，列表的下标用于报数的统计"""
    current_person_list_length = total_persons
    while current_person_list_length:
        """计算每轮报数要淘汰的人的下标"""
        kick_index = (start_index + interval - 1) % current_person_list_length#通过求余实现环形计数
        start_index   =kick_index #下一周期k,第一个报数人的索引下标=上一次报完数所删除元素的下标

        """淘汰这个人"""
        eliminated_person_name = total_persons_name.pop(kick_index)#取出序列对应下标的值（人员编号），并删除
        current_person_list_length = current_person_list_length-1
        kick_order_list.append(eliminated_person_name)#在删除列表末尾添加被删除人员编号的值
        
    print("淘汰顺序：")
    """enumerate() 是一个内置函数，用于在遍历序列时同时获取索引和值"""
    for i, person in enumerate(kick_order_list,1):#产生元组（索引，值）给变量i,person，索引可通过设置从1开始表示
        print(f"第{i}轮淘汰: {(person)}号")
        
    """打印最后幸存者"""
    print(f"最后幸存者: {kick_order_list[-1]}号")
    return kick_order_list



def calculate_josephusring_survivor_queue(total_persons , interval , start_index=0 , direction="CLOCKWISE"):

    # 创建队列并初始化所有人
    total_persons_name = deque(range(total_persons))
    kick_order_list = []
    
    if(direction=="ANTI_CLOCKWISE"):
       total_persons_name.reverse()
       start_index = total_persons-start_index-1

    # 如果起始位置不是 1，调整队列顺序
    if start_index > 0:
        # 将前面的人移到队列末尾
        total_persons_name.rotate(-start_index)
    
    # 模拟约瑟夫环过程
    while len(total_persons_name) > 0:
        # 报数 interval-1 次，将前面的人移到队列末尾
        total_persons_name.rotate(-(interval - 1))
        
        # 第 interval 个人出列
        kick_order_list.append(total_persons_name.popleft())

    return kick_order_list






#这个文件的运行入口
if __name__ == "__main__":
    """"验证程序的正确性"""
    up_test1 = calculate_josephusring_survivor_list(5, 2, 2,"CLOCKWISE")
    if up_test1==[3,0,2,1,4]:
       print("递增报数验证正确")
       up_test1 = 1
    else:
       print("递增报数验证错误")   
       up_test1 = 0

    down_test2 = calculate_josephusring_survivor_list(5, 2, 2,"ANTI_CLOCKWISE")
    if down_test2==[1,4,2,3,0]:
       print("递减报数验证正确")
       down_test2 = 1  
    else:
        print("递减报数验证错误")
        down_test2 = 0

    """程序正确才运行所设置的参数"""
    if up_test1==1 and down_test2==1:
       
      try:
        total_persons = int(input("总人数 total_persons: "))
        interval = int(input("报数 interval: "))
        start_index= int(input(f"起始位置 start_index: "))
        direction = input("derictions (CLOCKWISE/ANTI_CLOCKWISE): ").strip().upper()
            
        "测试列表的时间"
        start_time = time.time()
        kick_order_list1 = calculate_josephusring_survivor_list(total_persons,interval,start_index, direction)
        list_time = time.time() - start_time
        print(f"列表法用时: {list_time:.6f} 秒")

        "测试队列的时间"
        start_time = time.time()
        kick_order_queue2 = calculate_josephusring_survivor_queue(total_persons,interval,start_index, direction)
        queue_time = time.time() - start_time
        print(f"队列法用时: {queue_time:.6f} 秒")

        print(f"出列顺序: {kick_order_list1}")
        print(f"出列顺序: {kick_order_queue2}")
      
      except ValueError:
        print("请输入有效的数字!")

