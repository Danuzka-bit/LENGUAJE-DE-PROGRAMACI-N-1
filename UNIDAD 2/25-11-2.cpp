#include <iostream>

using namespace std;

int main() {
    int n = 5;
    int ant2 = 0; // fibo(0)
    int ant1 = 1; // fibo(1)
    int acumuladoSerie = 0;

    cout << "Posicion: 0, 1";
    cout << "\nSerie:    0, 1";
    acumuladoSerie = ant2 + ant1;

    for (int i = 2; i <= n; i++) {
        int actual = ant1 + ant2; // acumula los dos anteriores
        cout << ", " << actual;
        acumuladoSerie += actual; // acumula la suma de la serie

        ant2 = ant1;
        ant1 = actual;
    }

    cout << "\n\nSuma acumulada de la serie (0 a " << n << "): " << acumuladoSerie << endl;

    return 0;
}
