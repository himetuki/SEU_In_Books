#include<iostream>
#include<algorithm>
#include<fstream>
using namespace std;

//计算阶乘
int factorial(int n) {
	int sum = 1;
	for (int i = 2; i <= n; i++)
		sum *= i;
	return sum;
}

//计算字典序
int calculate(int* a, int order,int n) {

	//计算到最后一位时,返回0
	if (order == n - 1)
		return 0;

	//计算第order位可排列数字的个数
	int count = a[order] - 1;
	for (int i = 0; i < order; i++)
		if (a[i] < a[order])
			count--;

	//计算第order位到最后一位除当前数字外其他可能数字的全排列数
	int result = count*factorial(n - order - 1);

	//计算下一位
	return result + calculate(a, order + 1, n);
}

bool next(int *a,int order,int n) {
	//若无更大字典序,返回false
	if (order < 0) {
		return 0;
	}

	//
	for (int i = order - 1; i > -1; i--) {
		//寻找当前位置之前比当前位小的数字
		if (a[order] > a[i]) {
			//交换当前数字与目标数字
			swap(a[i], a[order]);

			//将目标位之后的数字按升序排序
			sort(a + i + 1, a + n);

			//返回true
			return 1;
		}
	}

	//当前位置到最后一位已是最大字典序,计算前一位的next
	return next(a, order - 1, n);

}
int main() {
	ifstream infile("./input.txt");
	ofstream outfile("./output.txt", ios::out);
	int n;
	infile >> n;
	int *a = new int[n];
	for (int i = 0; i < n; i++)
		infile >> a[i];
	outfile << calculate(a, 0, n)<<"\n";
	if (next(a, n - 1, n))
		for (int i = 0; i < n; i++)
			outfile << a[i] << ' ';
	else
		outfile << "当前排列字典序值已是最大,无下一个排列";
	system("pause");
	return 0;
}