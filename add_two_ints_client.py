#!/usr/bin/env python3
import rospy
from beginner_tutorials.srv import AddTwoInts, AddTwoIntsRequest

def add_two_ints_client(x, y):
    # 等待服务端启动，等待 /add_two_ints 服务可用
    rospy.wait_for_service('/add_two_ints')
    try:
        # 创建服务代理，连接服务
        add_ints = rospy.ServiceProxy('/add_two_ints', AddTwoInts)
        # 发送请求，传入两个整数
        resp = add_ints(x, y)
        return resp.sum
    except rospy.ServiceException as e:
        rospy.logerr("服务调用失败: %s" % e)

if __name__ == "__main__":
    # 节点名字
    rospy.init_node('add_two_ints_client_node')
    # 从终端命令行获取两个参数
    if len(rospy.myargv()) != 3:
        print("用法：rosrun beginner_tutorials add_two_ints_client.py 数字1 数字2")
        print("例如：rosrun beginner_tutorials add_two_ints_client.py 12 34")
    else:
        a = int(rospy.myargv()[1])
        b = int(rospy.myargv()[2])
        print(f"请求：{a} + {b}")
        res = add_two_ints_client(a, b)
        print(f"返回求和结果 sum = {res}")

