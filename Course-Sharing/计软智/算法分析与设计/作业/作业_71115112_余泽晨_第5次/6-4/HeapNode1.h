#pragma once
class HeapNode
{
	friend class Knap;
public:
	operator int() const { return uprofit; }//设置节点的权值

private:
	int uprofit, profit;
	int weight;
	int level;
	int *x;
};
