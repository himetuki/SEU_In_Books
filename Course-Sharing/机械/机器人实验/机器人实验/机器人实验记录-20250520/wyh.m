clear;
clc;
%dobot建模
L(1)=Link([0,0.008,0,-pi/2]);%长度单位为m
L(2)=Link([0, 0, 0.135, 0]);
L(3)=Link([0,0,0.147,0]);
%L(4)=Link([0,0,0.0597,-pi/2]);第4轴不用验证
L(1).qlim=[deg2rad(-90) deg2rad(90)];
L(2).qlim=[deg2rad(-90) deg2rad(-5)];
L(3).qlim=[deg2rad(-10) deg2rad(90)];
dobot_model=SerialLink(L, 'name','dobot');%将三根轴串到一起
q0=[0 -pi/2 pi/2];
%dobot_model.plot(q0);
figure(1);
dobot_model.teach;
dobot_model.display;
dobot_model.plot([0,-pi/2,pi/2])
% 书写一根线，长50mm.
% path=[0.2457948 0.0434833 -0.0136536;0.2457948 0.0934833 -0.0136536];%起点坐标，通过dobot studio软件检测实时位置
path=[0.2 0 0.05;0.25 0 0.05;0.25,0.1,0.05];%起点坐标，通过dobot studio软件检测实时位置
%path=[0.2 0 -0.01;0.25 0 -0.01];%起点坐标，通过dobot studio软件检测实时位置
plot3(path(:,1),path(:,2),path(:,3),'color','k','LineWidth',2);
p=mstraj(path,[0.3 0.3 0.3],[],[0.2190996 0.0260347 0],0.02,0.2);
%mstraj 函数，将标量轨迹扩展成向量，将轨迹转换成连续路径。
%[0.3 0.3 0.3]是分别在x,y,z方向上的最大速度，
%[0.2190996 0.0260347 0]，初始坐标
%0.1 采样间隔
%0.2加速时间
%p是x-y-z坐标的序列
Tp=transl(p);%转换成笛卡尔位姿，Tp是一系列的齐次变换矩阵，代表了路径上的每个点的位姿。
Tq=homtrans(transl(0.250,0,-0.0589),Tp);
%线的起始点，
%dobot_model.tool=trotx(pi);
q=dobot_model.ikine(Tp,'mask',[1 1 1 0 0 0]);
qq=q*180/pi;
qq(:,2)=qq(:,2)+90;
qq;
figure(1);
dobot_model.plot(q);%绘制动画