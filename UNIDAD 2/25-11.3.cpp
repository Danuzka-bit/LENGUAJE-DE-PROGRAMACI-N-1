#include <iostream>
using namespace std;

void Hanoi(int n, char A, char B, char C)
{
    if (n == 1)
    {
        cout << "Mover disco 1 de " << A << " a " << C << endl;
    }
    else
    {
        Hanoi(n - 1, A, C, B);

        cout << "Mover disco " << n << " de " << A << " a " << C << endl;

        Hanoi(n - 1, B, A, C);
    }
}

int main()
{
    int n;

    cout << "TORRES DE HANOI" << endl;
    cout << "Ingrese la cantidad de discos: ";
    cin >> n;

    Hanoi(n, 'A', 'B', 'C');

    return 0;
}
