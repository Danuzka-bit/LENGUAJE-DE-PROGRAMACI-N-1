#include <iostream>

using namespace std;

// Función para intercambiar dos elementos de manera manual
void intercambiar(int &a, int &b) {
    int aux = a;
    a = b;
    b = aux;
}

// Función de partición (esquema de Lomuto)
int particion(int datos[], int inicio, int fin) {
    int pivote = datos[fin]; // Tomamos el último elemento como pivote
    int i = (inicio - 1);

    for (int j = inicio; j <= fin - 1; j++) {
        if (datos[j] <= pivote) {
            i++;
            intercambiar(datos[i], datos[j]);
        }
    }
    intercambiar(datos[i + 1], datos[fin]);
    return (i + 1);
}

// Función principal recursiva de Quicksort
void quicksort(int datos[], int inicio, int fin) {
    if (inicio < fin) {
        int pi = particion(datos, inicio, fin);

        // Ordenar recursivamente los elementos antes y después de la partición
        quicksort(datos, inicio, pi - 1);
        quicksort(datos, pi + 1, fin);
    }
}

// Función auxiliar para mostrar el arreglo
void mostrarArreglo(int datos[], int tam) {
    for (int k = 0; k < tam; k++) {
        cout << datos[k] << " ";
    }
    cout << endl;
}

int main() {
    int datos[] = {64, 25, 12, 22, 11};
    int n = 5;

    cout << "Arreglo original: ";
    mostrarArreglo(datos, n);

    quicksort(datos, 0, n - 1);

    cout << "Arreglo ordenado: ";
    mostrarArreglo(datos, n);

    return 0;
}
