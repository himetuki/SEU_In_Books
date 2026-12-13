#pragma once
#include"MaxHeap.h"
#include"HeapNode1.h"
class Knap
{
	friend int Knapsack(int*, int*, int, int, int*);
public:
	int MaxKnapSack();

private:
	MaxHeap<HeapNode> *H;
	int Bound(int i);
	void AddNode(int up,int cp,int cw,bool ch,int lev,int *x);
	int c;//背包容量
	int n;//物品总数
	int *w;//物品重量数组
	int *p;//物品价值数组
	int cw;//当前重量
	int cp;//当前价值
	int *bestx;//最优解
};

int Knap::MaxKnapSack()
{
	H = new MaxHeap<HeapNode>(1000);
	HeapNode N;
	N.x = new int[n + 1];
	bestx = new int[n + 1];
	int i = 1;
	cw = cp = 0;
	int bestp = 0;
	int up = Bound(1);
	while (i != n + 1) {
		int wt = cw + w[i];
		if (wt <= c) {
//将满足可行解的当前扩展节点的左孩子加入优先级队列中
			if (cp + p[i] > bestp)
				bestp = cp + p[i];
			AddNode(up, cp + p[i], cw + w[i], true, i + 1, bestx);
		}
			up = Bound(i + 1);
//将可能包含最优解的当前扩展节点的右孩子加入优先级队列中
		if (up >= bestp)
			AddNode(up, cp, cw, false, i + 1, bestx);

		N = H->Top();
		H->Pop();
		cp = N.profit;
		up = N.uprofit;
		cw = N.weight;
		i = N.level;

		for (int j = 0; j <= n; j++)
			bestx[j] = N.x[j];
	}
	for (int j = 0; j <= n; j++)
		bestx[j] = N.x[j];
	return bestp;
}

int Knap::Bound(int i)
{
	int cleft = c - cw;//剩余容量
	int b = cp;//价值上界

			   //以物品单位价值递减序装填剩余容量
	while (i <= n&&w[i] <= cleft) {
		cleft -= w[i];
		b += p[i];
		i++;
	}

	//装满剩余容量
	if (i <= n)
		b += 1.0*p[i] / w[i] * cleft;
	return b;
}

void Knap::AddNode(int up, int cp, int cw, bool ch, int lev, int * x)
{
	//将新节点插入最大堆中
	HeapNode N;
	N.x = new int[n + 1];
	for (int j = 0; j <= n; j++)
		N.x[j] = x[j];
	N.uprofit = up;
	N.profit = cp;
	N.weight = cw;
	N.level = lev;
	N.x[lev - 1] = ch;
	H->Push(N);
}