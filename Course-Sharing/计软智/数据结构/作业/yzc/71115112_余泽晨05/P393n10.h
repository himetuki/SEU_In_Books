#pragma once

#include <list>
#include<iostream>
using namespace std;

// 邻接表节点
class AdjListNode {

private:
	int v;

public:
	AdjListNode(int v) {
		this->v = v;
	}

	int getV() {
		return v;
	}

};

// 图
class Graph {

private:
	int V;    // 顶点个数
	list<AdjListNode> *adj;
	int* dfn;
	int* low;
	int* lastV;//记录相邻顶点
	int num;

public:
	Graph(int V);
	void addEdge(int u, int v);
	void tarjin();
	void tarjin(const int u, const int v);
	void getBridge();
};