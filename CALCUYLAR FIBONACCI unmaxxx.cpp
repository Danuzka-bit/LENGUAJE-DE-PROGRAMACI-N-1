
#include <iostream>
using namespace std;

int calcularFibonacci(int n);

int main()
{
    int n;

    cout << "Ingrese la cantidad de numeros: ";
    cin >> n;
    cout << "Serie de Fibonacci:" << endl;
    calcularFibonacci(n);
    return 0;
}
int calcularFibonacci(int n)
{
    int a = 0, b = 1, c;
    for (int i = 1; i <= n; i++)
    {
        cout << a << " ,";
        c = a + b;
        a = b;
        b = c;
    }

    return 0;
}

