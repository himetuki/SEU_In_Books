import threading
import DobotDll
Type as dType

CON_STR = {
    dType.DobotConnect.DobotConnect_NoError:  "DobotConnect_NoError",
    dType.DobotConnect.DobotConnect_NotFound: "DobotConnect_NotFound",
    dType.DobotConnect.DobotConnect_Occupied: "DobotConnect_Occupied"}

#将dll读取到内存中并获取对应的CDLL实例
#Load Dll and get the CDLL object
api = dType.load()
#建立与dobot的连接
#Connect Dobot
state = dType.ConnectDobot(api, 'COM3', 115200)[0]
print("Connect status:",CON_STR[state])

if (state == dType.DobotConnect.DobotConnect_NoError):
    global joint1,joint2,joint3,joint4
    #清空队列
    #Clean Command Queued
    dType.SetQueuedCmdClear(api)
    
    #设置运动参数
    #Async Motion Params Setting
    # 设置零位参数、获取零位参数、设置回零位命令。机械臂默认零位为（0°, 45°,45°，0°）所对应的坐标值
    dType.SetHOMEParams(api, 220, 0, 50, 200, isQueued = 1)  #X Y Z R
    #设置关节点位参数,用于控制再现运动的速度实现运动的快慢控制
    #PTP 模式下 4 轴关节速度,PTP 模式下 4 轴关节加速度
    dType.SetPTPJointParams(api, 200, 200, 200, 200, 200, 200, 200, 200, isQueued = 1)
    #设置和获取点位公共参数
    #前位PTP 模式速度比例，关节和坐标轴模式共用，后位PTP 模式加速度比例，关节和坐标轴模式共用
    dType.SetPTPCommonParams(api, 100, 100, isQueued = 1)

    #回零调用该接口前如果未调用 SetHOMEParams 接口，则表示直接回零至系统设置的位置。
    #如果调用了 SetHOMEParams 接口，则回零至用户自定义的位置

    #Async Home
    #dType.SetHOMECmd(api, temp = 0, isQueued = 1)

    search_file = r"C:\Users\cdl\Desktop\dianwei.txt"
    with open(search_file, "r") as file_to_read:
        while True:
            line = file_to_read.readlines()  # 整行读取数据
            for lines in line:
                a = []
                b = []
                c = []
                d = []
                if not lines:
                    i=i+1
                    break
                lines = lines.split(" ")
                #print(lines)
                joint1 = float(lines[0])
                joint2 = float(lines[1])
                joint3 = float(lines[2])
                joint4 = float(lines[3])
                #print(type(p_tmp),p_tmp)    
                #print(joint1)       
                #a.append(joint1)  # 添加新读取的数据 
                #b.append(joint2)  # 添加新读取的数据 
                #c.append(joint3)  # 添加新读取的数据 
                #d.append(joint4)  # 添加新读取的数据 
              #设置 PTP 模式下各关节坐标轴的速度和加速度
                lastIndex = dType.SetPTPJointParams(api, 50, 50, 50,50, 15, 15, 15, 15, isQueued = 1)[0]
                print(joint1)
                #吸盘使能，吸气状态/码垛增加，
                dType.SetEndEffectorSuctionCup(api, 1, 1, isQueued=1)

                #执行 PTP 指令  
                dType.SetPTPCmd(api, dType.PTPMode.PTPMOVJANGLEMode,joint1,joint2,joint3,joint4,0)
                #dType.SetJOGCmd(api,1,3,1)
                #dType.WAITCmd(20)
                
                #吸盘使能，呼气状态
                dType.SetEndEffectorSuctionCup(api, 1, 0, isQueued=1)

                
    #设置ptpcmd内容并将命令发送给dobot
    #Async PTP Motion

    #for i in range(0,5):
    #    if i % 2 == 0:
    #        offset = 50
    #    else:
    #        offset = -50
    #    lastIndex = dType.SetPTPCmd(api, dType.PTPMode.PTPMOVLXYZMode, 200 + offset, offset, offset, offset, isQueued = 1)[0]
    #    #执行点位功能  直线运动模式 运动模式参数：x,y,z,r 为 ptpMode 运动方式的参数，可为坐标//关节角度、或者坐标/角度增量
    #开始执行指令队列
    #Start to Execute Command Queue
    dType.SetQueuedCmdStartExec(api)

    #如果还未完成指令队列则等待
    #Wait for Executing Last Command 
    while lastIndex > dType.GetQueuedCmdCurrentIndex(api)[0]:
        dType.dSleep(100)

    #停止执行指令
    #Stop to Execute Command Queued
    dType.SetQueuedCmdStopExec(api)

    #断开连接
    #Disconnect Dobot
    dType.DisconnectDobot(api)
