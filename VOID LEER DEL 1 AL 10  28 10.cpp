#include <iostream>
using namespace std;
void imprimirNumeros(int inicio, int fin); // Modular */

// Modular modular
int main() {
    imprimirNumeros(1, 10); // Imprimir números 1 al 10
}

// ImprimirNumeros (int inicio, int fin)
void imprimirNumeros(int inicio, int fin) {
    for (int i=inicio; i<=fin; ++i) {
        cout << i << " ";
    }
    cout << std::endl;
}
