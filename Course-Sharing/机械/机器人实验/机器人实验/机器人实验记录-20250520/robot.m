%dobot建模
L(1)=Link([0,0.008,0,-pi/2]);%长度单位为m
L(2)=Link([0, 0, 0.135, 0]);
L(3)=Link([0,0,0.147,0]);
%L(4)=Link([0,0,0.0597,-pi/2]);
dobot_model=SerialLink(L, 'name','dobot');
q0=[0 0 0];
%dobot_model.plot(q0);
dobot_model.teach;

%书写一根线，长50mm.
path=[0.2190996 0.0260347 -0.0598191;0.2590996 0.0260347 -0.0598191];%起点坐标，通过dobot studio软件检测实时位置
plot3(path(:,1),path(:,2),path(:,3),'color','k','LineWidth',2);
p=mstraj(path,[0.3 0.3 0.3],[],[0.2190996 0.0260347 0],0.1,0.2);
%mstraj 函数，将标量轨迹扩展成向量，将轨迹转换成连续路径。
%[0.5 0.5 0.3]是分别在x,y,z方向上的最大速度，
%[0.2190996 0.0260347 0]，初始坐标
%0.1 采样间隔
%0.2加速时间
%p是x-y-z坐标的序列
Tp=transl(p);%转换成笛卡尔位姿，Tp是一系列的齐次变换矩阵，代表了路径上的每个点的位姿。
Tq=homtrans(transl(0.250,0,-0.0589),Tp);
%线的起始点，
%dobot_model.tool=trotx(pi);
q=dobot_model.ikine(Tp,'mask',[1 1 1 0 0 0]);
dobot_model.plot(q);%绘制动画

