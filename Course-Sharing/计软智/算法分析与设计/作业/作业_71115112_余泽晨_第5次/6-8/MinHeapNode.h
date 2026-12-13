#pragma once
class MinHeapNode
{
	friend class Traveling;
public:
	operator int() const { return lcost; }//设置节点权值
private:
	int lcost,
		cc,
		rcost;
	int s,
		*x;
};
