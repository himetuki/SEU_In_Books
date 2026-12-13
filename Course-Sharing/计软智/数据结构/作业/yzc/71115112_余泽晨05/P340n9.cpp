#include "P340n9.h"
#include<iostream>
using namespace std;

AdjList::AdjList()
{
	int v = 0, e = 0;
	cout << "请输入顶点数和边数" << endl;
	cin >> v >> e;
	while (v < 1 || e < 1) {
		cout << "顶点数和边数不能小于1,请重新输入" << endl;
		cin >> v >> e;
	}
	vertices = v;
	edges = e;

	header = new Node*[vertices];
	for (int i = 0; i < vertices; i++) {
		header[i] = new Node(i, i);
	}
	int currentRow = 0;
	Node *last = header[0];
	int v1, v2;
	for (int i = 0; i < e; i++) {
		cout << "请输入与边相连的两个顶点" << endl;
		cin >> v1 >> v2;
		while (v1<0 || v2<0 || v1>v - 1 || v2>v - 1 || v1 == v2) {
			cout << "顶点不存在或重复,请重新输入" << endl;
			cin >> v1 >> v2;
		}		

		if (v1 > currentRow) {
			currentRow = v1;
			last = header[currentRow];
		}
		last = last->next = new Node(v1, v2);
	}
}

void AdjList::print()
{
	Node* currentNode;
	for (int i = 0; i < vertices - 1; i++) {
		currentNode = header[i]->next;
		while (currentNode)
		{
			cout << "(" << currentNode->u << "," << currentNode->v << ")" << endl;
			currentNode = currentNode->next;
		}
	}
}

int main() {

	AdjList adjlist;
	adjlist.print();
	system("pause");
	return 0;
}


