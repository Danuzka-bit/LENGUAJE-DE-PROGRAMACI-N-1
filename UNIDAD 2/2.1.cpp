#include <iostream>

using namespace std;

// Función para mostrar el arreglo
void mostrarArreglo(int arr[], int n) {
    for (int i = 0; i < n; i++) {
        cout << arr[i] << " ";
    }
    cout << endl;
}

// Función para copiar un arreglo a otro (para no perder el original)
void copiarArreglo(int origen[], int destino[], int n) {
    for (int i = 0; i < n; i++) {
        destino[i] = origen[i];
    }
}

// 1. Método por Selección
void pruebaSeleccion(int arr[], int n) {
    cout << "\n--- PRUEBA DE ESCRITORIO: ORDENAMIENTO POR SELECCION ---" << endl;
    cout << "   -> Estado inicial: ";
    mostrarArreglo(arr, n);

    for (int i = 0; i < n - 1; i++) {
        int min_idx = i;
        for (int j = i + 1; j < n; j++) {
            if (arr[j] < arr[min_idx]) {
                min_idx = j;
            }
        }
        if (min_idx != i) {
            int temp = arr[i];
            arr[i] = arr[min_idx];
            arr[min_idx] = temp;
            cout << "Pasada " << (i + 1) << " (Intercambio en pos " << i << " y " << min_idx << "): ";
        } else {
            cout << "Pasada " << (i + 1) << " (Sin cambios necesarios): ";
        }
        mostrarArreglo(arr, n);
    }
    cout << "Resultado final (Seleccion): ";
    mostrarArreglo(arr, n);
}

// 2. Método Burbuja
void pruebaBurbuja(int arr[], int n) {
    cout << "\n--- PRUEBA DE ESCRITORIO: ORDENAMIENTO BURBUJA ---" << endl;
    cout << "   -> Estado inicial: ";
    mostrarArreglo(arr, n);

    for (int i = 0; i < n - 1; i++) {
        bool intercambiado = false;
        cout << "--- Pasada externa " << (i + 1) << " ---" << endl;
        for (int j = 0; j < n - i - 1; j++) {
            cout << "   Comparando arr[" << j << "]=" << arr[j] << " con arr[" << (j + 1) << "]=" << arr[j + 1] << endl;
            if (arr[j] > arr[j + 1]) {
                int temp = arr[j];
                arr[j] = arr[j + 1];
                arr[j + 1] = temp;
                intercambiado = true;
                cout << "      -> Intercambio realizado: ";
                mostrarArreglo(arr, n);
            }
        }
        if (!intercambiado) {
            cout << "   No hubo intercambios. El arreglo ya esta ordenado." << endl;
            break;
        }
    }
    cout << "Resultado final (Burbuja): ";
    mostrarArreglo(arr, n);
}

// 3. Método por Inserción
void pruebaInsercion(int arr[], int n) {
    cout << "\n--- PRUEBA DE ESCRITORIO: ORDENAMIENTO POR INSERCION ---" << endl;
    cout << "   -> Estado inicial: ";
    mostrarArreglo(arr, n);

    for (int i = 1; i < n; i++) {
        int key = arr[i];
        int j = i - 1;
        cout << "Tomando elemento actual key = " << key << " en indice " << i << endl;
        while (j >= 0 && arr[j] > key) {
            arr[j + 1] = arr[j];
            j = j - 1;
        }
        arr[j + 1] = key;
        cout << "   -> Despues de insertar " << key << ": ";
        mostrarArreglo(arr, n);
    }
    cout << "Resultado final (Insercion): ";
    mostrarArreglo(arr, n);
}

// 4. Método por Inserción con Incremento (Shell Sort)
void pruebaInsercionConIncremento(int arr[], int n) {
    cout << "\n--- PRUEBA DE ESCRITORIO: INSERCION CON INCREMENTO (SHELL) ---" << endl;
    cout << "   -> Estado inicial: ";
    mostrarArreglo(arr, n);

    for (int gap = n / 2; gap > 0; gap /= 2) {
        cout << ">>> Usando intervalo (gap) = " << gap << endl;
        for (int i = gap; i < n; i += 1) {
            int temp = arr[i];
            int j;
            for (j = i; j >= gap && arr[j - gap] > temp; j -= gap) {
                arr[j] = arr[j - gap];
            }
            arr[j] = temp;
        }
        cout << "   -> Estado tras aplicar gap actual: ";
        mostrarArreglo(arr, n);
    }
    cout << "Resultado final (Shell Sort): ";
    mostrarArreglo(arr, n);
}

// Funciones auxiliares para QuickSort
int particion(int arr[], int bajo, int alto, int n) {
    int pivote = arr[alto];
    cout << "   [QuickSort] Particion con pivote " << pivote << " (desde indice " << bajo << " hasta " << alto << ")" << endl;
    int i = (bajo - 1);
    for (int j = bajo; j <= alto - 1; j++) {
        if (arr[j] < pivote) {
            i++;
            int temp = arr[i];
            arr[i] = arr[j];
            arr[j] = temp;
        }
    }
    int temp = arr[i + 1];
    arr[i + 1] = arr[alto];
    arr[alto] = temp;
    
    cout << "   -> Estado despues de particion: ";
    mostrarArreglo(arr, n);
    return (i + 1);
}

void quickSortRecursivo(int arr[], int bajo, int alto, int n) {
    if (bajo < alto) {
        int pi = particion(arr, bajo, alto, n);
        quickSortRecursivo(arr, bajo, pi - 1, n);
        quickSortRecursivo(arr, pi + 1, alto, n);
    }
}

// 5. Ordenamiento Rápido (QuickSort)
void pruebaOrdenamientoRapido(int arr[], int n) {
    cout << "\n--- PRUEBA DE ESCRITORIO: ORDENAMIENTO RAPIDO (QUICKSORT) ---" << endl;
    cout << "   -> Estado inicial: ";
    mostrarArreglo(arr, n);
    if (n > 0) {
        quickSortRecursivo(arr, 0, n - 1, n);
    }
    cout << "Resultado final (QuickSort): ";
    mostrarArreglo(arr, n);
}

int main() {
    int n;
    int original[100]; // Arreglo estatico tradicional (maximo 100 elementos)

    cout << "=== PRUEBAS DE ESCRITORIO PASO A PASO ===" << endl;
    cout << "Ingrese la cantidad de elementos (max 100): ";
    cin >> n;

    if (n <= 0 || n > 100) {
        cout << "Cantidad invalida." << endl;
        return 0;
    }

    cout << "Ingrese los " << n << " numeros:" << endl;
    for (int i = 0; i < n; i++) {
        cin >> original[i];
    }

    int opcion;
    do {
        int trabajo[100]; // Arreglo temporal para no modificar el original

        cout << "\n================ MENU DE PRUEBAS ================" << endl;
        cout << "Arreglo base: ";
        mostrarArreglo(original, n);
        cout << "-------------------------------------------------" << endl;
        cout << "1. Ver prueba de escritorio: Seleccion" << endl;
        cout << "2. Ver prueba de escritorio: Burbuja" << endl;
        cout << "3. Ver prueba de escritorio: Insercion" << endl;
        cout << "4. Ver prueba de escritorio: Insercion con Incremento (Shell)" << endl;
        cout << "5. Ver prueba de escritorio: Ordenamiento Rapido (QuickSort)" << endl;
        cout << "6. Cambiar datos del arreglo" << endl;
        cout << "7. Salir" << endl;
        cout << "Seleccione una opcion: ";
        cin >> opcion;

        switch (opcion) {
            case 1:
                copiarArreglo(original, trabajo, n);
                pruebaSeleccion(trabajo, n);
                break;
            case 2:
                copiarArreglo(original, trabajo, n);
                pruebaBurbuja(trabajo, n);
                break;
            case 3:
                copiarArreglo(original, trabajo, n);
                pruebaInsercion(trabajo, n);
                break;
            case 4:
                copiarArreglo(original, trabajo, n);
                pruebaInsercionConIncremento(trabajo, n);
                break;
            case 5:
                copiarArreglo(original, trabajo, n);
                pruebaOrdenamientoRapido(trabajo, n);
                break;
            case 6:
                cout << "Ingrese la nueva cantidad de elementos (max 100): ";
                cin >> n;
                if (n > 0 && n <= 100) {
                    cout << "Ingrese los " << n << " numeros:" << endl;
                    for (int i = 0; i < n; i++) {
                        cin >> original[i];
                    }
                } else {
                    cout << "Cantidad invalida." << endl;
                    n = 5;
                }
                break;
            case 7:
                cout << "¡Hasta luego!" << endl;
                break;
            default:
                cout << "Opcion no valida." << endl;
        }

    } while (opcion != 7);

    return 0;
}
