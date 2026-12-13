/*给定函数y=f(x) 在点x0 <x1 <···<xn 上的值 y0 =f(x0),y1 =f(x1),··· ,yn = f(xn).编写求n次Lagrange 插值多项式 Ln(x) 的程序,所求近似值保留 5 位小数"
"以数据：x=[0.30, 0.42,0.50,0.58,0.66,0.72]，y=[1.04401,1.08462,1.11803,1.15603,1.19817,1.23223]为例，作五次Lagrange 插值多项式,并求x01=0.46,02=0.55,x3=0.60时候的函数近似值,并保留6位小数*/

#include <iostream>
#include <iomanip>
#include <cmath>
#include <vector>
#include <string>
#include <algorithm>

using namespace std;

vector<double> x{0.30, 0.42, 0.50, 0.58, 0.66, 0.72};
vector<double> y{1.04401, 1.08462, 1.11803, 1.15603, 1.19817, 1.23223};
int n = 6;

double L(double t)
{
    double sum = 0;
    for (int i = 0; i < n; i++)
    {
        double p = 1;
        for (int j = 0; j < n; j++)
        {
            if (i != j)
                p = p * (t - x[j]) / (x[i] - x[j]);
        }
        sum += y[i] * p;
    }
    return sum;
}

int main()
{
    cout << setprecision(7);
    cout << "n=" << n << endl;
    cout << "x01=0.46时候的函数近似值为：" << L(0.46) << endl;
    cout << "x02=0.55时候的函数近似值为：" << L(0.55) << endl;
    cout << "x03=0.60时候的函数近似值为：" << L(0.60) << endl;
    return 0;
}