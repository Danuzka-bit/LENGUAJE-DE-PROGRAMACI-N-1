#include <iostream>

using namespace std;

int numParticion = 1; // Contador global para numerar las particiones

// Función para imprimir el arreglo en formato [ a, b, c, ... ]
void mostrarArreglo(int datos[], int n) {
    cout << "[ ";
    for (int k = 0; k < n; k++) {
        cout << datos[k];
        if (k < n - 1) cout << ", ";
    }
    cout << " ]";
}

// Función para intercambiar dos elementos
void intercambiar(int &a, int &b) {
    int aux = a;
    a = b;
    b = aux;
}

// Función de partición que imprime el paso a paso de la prueba de escritorio
int particion(int datos[], int inicio, int fin, int n) {
    int pivote = datos[fin];
    int i = inicio - 1;

    cout << "Particion " << numParticion << ":   Tramo [ " << inicio << " ... " << fin << " ], ";
    cout << "Pivote = " << pivote << ", i = " << i << endl << endl;
    numParticion++;

    for (int j = inicio; j <= fin - 1; j++) {
        cout << "   j = " << j << " :  " << datos[j] << " <= " << pivote << " ?  ";
        
        if (datos[j] <= pivote) {
            i++;
            cout << "Si  -->  i = " << i;
            if (i == j) {
                cout << ", sin intercambio" << endl;
            } else {
                cout << ", intercambio datos[" << i << "] <-> datos[" << j << "] (" 
                     << datos[i] << " <-> " << datos[j] << ")" << endl;
                intercambiar(datos[i], datos[j]);
            }
        } else {
            cout << "No" << endl;
        }
    }

    int P = i + 1;
    cout << endl;
    cout << "   P = i + 1  =>  P = " << i << " + 1 = " << P << "  =>  P = " << P << endl;
    
    if (P != fin) {
        cout << "   intercambio datos[" << P << "] <-> datos[" << fin << "]" << endl;
        cout << "               " << datos[P] << " <-> " << datos[fin] << endl;
        intercambiar(datos[P], datos[fin]);
    } else {
        cout << "   (El pivote ya esta en su posicion final P = " << P << ")" << endl;
    }

    cout << endl << "   Resultado: ";
    mostrarArreglo(datos, n);
    cout << endl << "------------------------------------------------------------" << endl;

    return P;
}

// Función principal recursiva de Quick Sort
void quicksort(int datos[], int inicio, int fin, int n) {
    if (inicio < fin) {
        int P = particion(datos, inicio, fin, n);
        quicksort(datos, inicio, P - 1, n);
        quicksort(datos, P + 1, fin, n);
    }
}

int main() {
    int datos[] = {64, 25, 12, 22, 11};
    int n = 5;

    cout << "============================================================" << endl;
    cout << "          PRUEBA DE ESCRITORIO - METODO QUICK SORT          " << endl;
    cout << "============================================================" << endl;
    
    cout << "Dato inicial: ";
    mostrarArreglo(datos, n);
    cout << endl << "Indices:        0   1   2   3   4" << endl;
    cout << "------------------------------------------------------------" << endl;

    quicksort(datos, 0, n - 1, n);

    cout << "ARREGLO FINAL ORDENADO: ";
    mostrarArreglo(datos, n);
    cout << endl << "============================================================" << endl;

    return 0;
}
