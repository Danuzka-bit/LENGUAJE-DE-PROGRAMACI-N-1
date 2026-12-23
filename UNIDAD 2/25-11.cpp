#include <iostream>

using namespace std;

// Definición matemática recursiva de Fibonacci
int fibo(int n) {
    if (n <= 1) {
        return n; // fibo(0) = 0 y fibo(1) = 1
    }
    return fibo(n - 1) + fibo(n - 2);
}

int main() {
    int n;
    cout << "Ingrese la posicion maxima (n): ";
    cin >> n;

    if (n < 0) {
        cout << "La posicion debe ser un numero entero no negativo." << endl;
        return 1;
    }

    cout << "\nPosicion: ";
    for (int i = 0; i <= n; i++) {
        cout << i << (i < n ? ", " : "");
    }

    cout << "\nSerie:    ";
    for (int i = 0; i <= n; i++) {
        cout << fibo(i) << (i < n ? ", " : "");
    }

    cout << "\n\nfibo(" << n << ") = " << fibo(n) << endl;

    return 0;
}
