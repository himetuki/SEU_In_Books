#pragma once
#include"MinHeap.h"
#include"MinHeapNode.h"
#include<limits>
class Traveling
{
public:
	friend int main(void);
	Traveling() {};
	int BBTSP(int v[]);

private:
	int n,
		*bestp;
	int **a,		
		cc,
		bestc;
	const static int NoEdge = INT_MAX;
};

int Traveling::BBTSP(int v[]) {
	MinHeap<MinHeapNode> H(100);
	int *MinOut = new int[n + 1];
	int MinSum = 0;
	for (int i = 1; i <= n; i++) {
		int Min = NoEdge;
		for (int j = 1; j <= n; j++)
			if (a[i][j] != NoEdge && (a[i][j] < Min || Min == NoEdge))
				Min = a[i][j];
		if (Min == NoEdge)
			return NoEdge;
		MinOut[i] = Min;
		MinSum += Min;
	}

	MinHeapNode E;
	E.x = new int[n];	
	for (int i = 0; i < n; i++)
		E.x[i] = i + 1;
	E.s = E.cc = 0;
	E.rcost = MinSum;
	int bestc = NoEdge;

	while (E.s < n - 1 && E.lcost < bestc) {
		if (E.s == n - 2) {
			if (a[E.x[n - 2]][E.x[n - 1]] != NoEdge&&a[E.x[n - 1]][1] != NoEdge && (E.cc + a[E.x[n - 2]][E.x[n - 1]] + a[E.x[n - 1]][1] < bestc || bestc == NoEdge)) {
				bestc = E.cc + a[E.x[n - 2]][E.x[n - 1]] + a[E.x[n - 1]][1];
				for (int j = 0; j < n; j++)
					bestp[j] = E.x[j];
			}
			else
				delete[] E.x;
		}
		else {
			for (int i = E.s + 1; i < n;i++)
				if (a[E.x[E.s]][E.x[i]] != NoEdge) {
					int cc = E.cc + a[E.x[E.s]][E.x[i]];
					int rcost = E.rcost - MinOut[E.x[E.s]];
					int b = cc + rcost;
//将可能包含最优解的节点加入优先级队列中
					if (b < bestc || bestc == NoEdge) {
						MinHeapNode N;
						N.x = new int[n];
						for (int j = 0; j < n; j++)
							N.x[j] = E.x[j];
						N.x[E.s + 1] = E.x[i];
						N.x[i] = E.x[E.s + 1];
						N.cc = cc;
						N.s = E.s + 1;
						N.lcost = b;
						N.rcost = rcost;
						H.Push(N);
					}
				}
			delete[]E.x;
		}
		if (!H.IsEmpty()) {
			E = H.Top();
			H.Pop();
		}
	}

	if (bestc == NoEdge)
		return NoEdge;

	for (int i = 0; i < n; i++)
		v[i + 1] = bestp[i];

	while (!H.IsEmpty()) {
		delete[]E.x;
		E = H.Top();
		H.Pop();
	}
	return bestc;
}
