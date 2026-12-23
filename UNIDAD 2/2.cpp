#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

// Función auxiliar para mostrar el arreglo compatible con C++98
void mostrarPaso(const vector<int>& arr, string mensaje = "") {
    if (!mensaje.empty()) {
        cout << "   -> " << mensaje << ": ";
    }
    for (size_t i = 0; i < arr.size(); i++) {
        cout << arr[i] << " ";
    }
    cout << endl;
}

// 1. Método por Selección
void pruebaSeleccion(vector<int> arr) {
    int n = arr.size();
    cout << "\n--- PRUEBA DE ESCRITORIO: ORDENAMIENTO POR SELECCION ---" << endl;
    mostrarPaso(arr, "Estado inicial");

    for (int i = 0; i < n - 1; i++) {
        int min_idx = i;
        for (int j = i + 1; j < n; j++) {
            if (arr[j] < arr[min_idx]) {
                min_idx = j;
            }
        }
        if (min_idx != i) {
            swap(arr[i], arr[min_idx]);
            cout << "Pasada " << i + 1 << " (Intercambio en pos " << i << " y " << min_idx << ")";
            mostrarPaso(arr);
        } else {
            cout << "Pasada " << i + 1 << " (Sin cambios necesarios)";
            mostrarPaso(arr);
        }
    }
    cout << "Resultado final (Seleccion): ";
    mostrarPaso(arr);
}

// 2. Método Burbuja
void pruebaBurbuja(vector<int> arr) {
    int n = arr.size();
    cout << "\n--- PRUEBA DE ESCRITORIO: ORDENAMIENTO BURBUJA ---" << endl;
    mostrarPaso(arr, "Estado inicial");

    bool intercambiado;
    for (int i = 0; i < n - 1; i++) {
        intercambiado = false;
        cout << "--- Pasada externa " << i + 1 << " ---" << endl;
        for (int j = 0; j < n - i - 1; j++) {
            cout << "   Comparando arr[" << j << "]=" << arr[j] << " con arr[" << j + 1 << "]=" << arr[j + 1] << endl;
            if (arr[j] > arr[j + 1]) {
                swap(arr[j], arr[j + 1]);
                intercambiado = true;
                mostrarPaso(arr, "Intercambio realizado");
            }
        }
        if (!intercambiado) {
            cout << "   No hubo intercambios en esta pasada. El arreglo ya esta ordenado." << endl;
            break;
        }
    }
    cout << "Resultado final (Burbuja): ";
    mostrarPaso(arr);
}

// 3. Método por Inserción
void pruebaInsercion(vector<int> arr) {
    int n = arr.size();
    cout << "\n--- PRUEBA DE ESCRITORIO: ORDENAMIENTO POR INSERCION ---" << endl;
    mostrarPaso(arr, "Estado inicial");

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
        mostrarPaso(arr);
    }
    cout << "Resultado final (Insercion): ";
    mostrarPaso(arr);
}

// 4. Método por Inserción con Incremento (Shell Sort)
void pruebaInsercionConIncremento(vector<int> arr) {
    int n = arr.size();
    cout << "\n--- PRUEBA DE ESCRITORIO: INSERCION CON INCREMENTO (SHELL) ---" << endl;
    mostrarPaso(arr, "Estado inicial");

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
        mostrarPaso(arr, "Estado tras aplicar gap actual");
    }
    cout << "Resultado final (Shell Sort): ";
    mostrarPaso(arr);
}

// Funciones auxiliares para QuickSort con traza paso a paso
int particionConTraza(vector<int>& arr, int bajo, int alto) {
    int pivote = arr[alto];
    cout << "   [QuickSort] Particion con pivote " << pivote << " (desde indice " << bajo << " hasta " << alto << ")" << endl;
    int i = (bajo - 1);
    for (int j = bajo; j <= alto - 1; j++) {
        if (arr[j] < pivote) {
            i++;
            swap(arr[i], arr[j]);
        }
    }
    swap(arr[i + 1], arr[alto]);
    mostrarPaso(arr, "   -> Estado despues de particion");
    return (i + 1);
}

void quickSortRecursivoConTraza(vector<int>& arr, int bajo, int alto) {
    if (bajo < alto) {
        int pi = particionConTraza(arr, bajo, alto);
        quickSortRecursivoConTraza(arr, bajo, pi - 1);
        quickSortRecursivoConTraza(arr, pi + 1, alto);
    }
}

// 5. Ordenamiento Rápido (QuickSort)
void pruebaOrdenamientoRapido(vector<int> arr) {
    cout << "\n--- PRUEBA DE ESCRITORIO: ORDENAMIENTO RAPIDO (QUICKSORT) ---" << endl;
    mostrarPaso(arr, "Estado inicial");
    if (!arr.empty()) {
        quickSortRecursivoConTraza(arr, 0, arr.size() - 1);
    }
    cout << "Resultado final (QuickSort): ";
    mostrarPaso(arr);
}

int main() {
    int n;
    cout << "=== PRUEBAS DE ESCRITORIO PASO A PASO ===" << endl;
    cout << "Ingrese la cantidad de elementos: ";
    cin >> n;

    if (n <= 0) {
        cout << "Cantidad invalida." << endl;
        return 0;
    }

    vector<int> original(n);
    cout << "Ingrese los " << n << " numeros:" << endl;
    for (int i = 0; i < n; i++) {
        cin >> original[i];
    }

    int opcion;
    do {
        cout << "\n================ MENU DE PRUEBAS ================" << endl;
        cout << "Arreglo base: ";
        mostrarPaso(original);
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
                pruebaSeleccion(original);
                break;
            case 2:
                pruebaBurbuja(original);
                break;
            case 3:
                pruebaInsercion(original);
                break;
            case 4:
                pruebaInsercionConIncremento(original);
                break;
            case 5:
                pruebaOrdenamientoRapido(original);
                break;
            case 6:
                cout << "Nueva cantidad de elementos: ";
                cin >> n;
                original.resize(n);
                cout << "Ingrese los " << n << " numeros:" << endl;
                for (int i = 0; i < n; i++) {
                    cin >> original[i];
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
