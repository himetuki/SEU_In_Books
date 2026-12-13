#include<iostream>
#include<fstream>
#include<string>
#include<sstream>
using namespace std;

//计算阶乘
int factorial(int n) {
	return n == 1 || n == 0 ? 1 : n*factorial(n - 1);
}

//计算C(m,n),长度为n的升序字符串总个数为C(26,n)
int f1(int n,int m) {
	int sum = 1;
	for (int i = n - m + 1; i <= n; i++) {
		sum *= i;
	}	
	return sum / factorial(m);
}

//计算n位长的升序字符串的m位前的字符串的总个数
int f2(int last, int next, int m) {
	int sum = 0;
	for (int i = last + 1; i < next; i++) {
		sum += f1(26 - i, m - 1);
	}
	return sum;
}

//计算字符串编码
int encode(string s) {
	int sum = 1;
	int size = s.length();
	for (int i = 1; i < size; i++) {
		//计算1-n-1位升序字符串个数
		sum += f1(26, i);

		//计算以某一字母开头的n位最小升序字符串到目标字符串个数
		sum += f2(s[i - 1] - 'a' + 1, s[i] - 'a' + 1, size - i);
	}

	//计算以a开头到以某一字母开头的n位升序字符串个数
	sum += f2(0, s[0] - 'a' + 1, size);

	return sum;
}

int main() {
	ifstream infile("./input.txt");
	ofstream outfile("./output.txt", ios::out);
	string s;
	getline(infile, s);
	stringstream stream;
	stream << s;
	int i = 0;
	stream >> i;
	while (i-->0) {
		s.clear();
		getline(infile, s);
		outfile << encode(s) << "\n";
	}
	system("pause");
	return 0;
}