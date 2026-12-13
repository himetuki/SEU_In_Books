#pragma once
#include"bbNode.h"

class HeapNode
{
	friend class Knap;
public:
	operator int() const{ return uprofit; }//设置节点的权值

private:
	int uprofit;
	int profit;
	int weight;
	int level;
	bbNode *ptr;
};
