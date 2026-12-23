#include <iostream>

using namespace std;

// Función para mostrar el arreglo con formato limpio
void mostrarArreglo(int arr[], int n) {
    cout << "[ ";
    for (int i = 0; i < n; i++) {
        cout << arr[i] << (i < n - 1 ? ", " : " ");
    }
    cout << "]";
}

// Función para copiar un arreglo a otro
void copiarArreglo(int origen[], int destino[], int n) {
    for (int i = 0; i < n; i++) {
        destino[i] = origen[i];
    }
}

// 1. Método por Selección
void pruebaSeleccion(int arr[], int n) {
    cout << "\n==================================================" << endl;
    cout << "     PRUEBA DE ESCRITORIO: ORDENAMIENTO SELECCION" << endl;
    cout << "==================================================" << endl;
    cout << " Estado inicial: ";
    mostrarArreglo(arr, n);
    cout << "\n--------------------------------------------------" << endl;

    for (int i = 0; i < n - 1; i++) {
        int min_idx = i;
        for (int j = i + 1; j < n; j++) {
            if (arr[j] < arr[min_idx]) {
                min_idx = j;
            }
        }
        
        cout << " Pasada " << (i + 1) << ":" << endl;
        if (min_idx != i) {
            int temp = arr[i];
            arr[i] = arr[min_idx];
            arr[min_idx] = temp;
            cout << "   -> Intercambio menor en pos [" << i << "] y [" << min_idx << "]" << endl;
        } else {
            cout << "   -> El elemento ya esta en su lugar (sin cambios)" << endl;
        }
        cout << "   -> Arreglo:     ";
        mostrarArreglo(arr, n);
        cout << "\n--------------------------------------------------" << endl;
    }
    cout << " RESULTADO FINAL: ";
    mostrarArreglo(arr, n);
    cout << "\n==================================================\n" << endl;
}

// 2. Método Burbuja
void pruebaBurbuja(int arr[], int n) {
    cout << "\n==================================================" << endl;
    cout << "      PRUEBA DE ESCRITORIO: ORDENAMIENTO BURBUJA" << endl;
    cout << "==================================================" << endl;
    cout << " Estado inicial: ";
    mostrarArreglo(arr, n);
    cout << "\n--------------------------------------------------" << endl;

    for (int i = 0; i < n - 1; i++) {
        bool intercambiado = false;
        cout << " [ Pasada Externa #" << (i + 1) << " ]" << endl;
        
        for (int j = 0; j < n - i - 1; j++) {
            cout << "    * Comparamos arr[" << j << "]=" << arr[j] << " con arr[" << (j + 1) << "]=" << arr[j + 1] << " -> ";
            if (arr[j] > arr[j + 1]) {
                int temp = arr[j];
                arr[j] = arr[j + 1];
                arr[j + 1] = temp;
                intercambiado = true;
                cout << "INTERCAMBIO: ";
                mostrarArreglo(arr, n);
                cout << endl;
            } else {
                cout << "Correcto (sin cambio)" << endl;
            }
        }
        
        if (!intercambiado) {
            cout << "    * No hubo intercambios. ¡El arreglo ya esta ordenado!" << endl;
            break;
        }
        cout << "--------------------------------------------------" << endl;
    }
    cout << " RESULTADO FINAL: ";
    mostrarArreglo(arr, n);
    cout << "\n==================================================\n" << endl;
}

// 3. Método por Inserción
void pruebaInsercion(int arr[], int n) {
    cout << "\n==================================================" << endl;
    cout << "     PRUEBA DE ESCRITORIO: ORDENAMIENTO INSERCION" << endl;
    cout << "==================================================" << endl;
    cout << " Estado inicial: ";
    mostrarArreglo(arr, n);
    cout << "\n--------------------------------------------------" << endl;

    for (int i = 1; i < n; i++) {
        int key = arr[i];
        int j = i - 1;
        cout << " Tomando elemento 'key' = " << key << " en indice [" << i << "]" << endl;
        
        while (j >= 0 && arr[j] > key) {
            arr[j + 1] = arr[j];
            j = j - 1;
        }
        arr[j + 1] = key;
        
        cout << "   -> Despues de insertar: ";
        mostrarArreglo(arr, n);
        cout << "\n--------------------------------------------------" << endl;
    }
    cout << " RESULTADO FINAL: ";
    mostrarArreglo(arr, n);
    cout << "\n==================================================\n" << endl;
}

// 4. Método por Inserción con Incremento (Shell Sort)
void pruebaInsercionConIncremento(int arr[], int n) {
    cout << "\n==================================================" << endl;
    cout << "   PRUEBA DE ESCRITORIO: INSERCION CON INCREMENTO" << endl;
    cout << "==================================================" << endl;
    cout << " Estado inicial: ";
    mostrarArreglo(arr, n);
    cout << "\n--------------------------------------------------" << endl;

    for (int gap = n / 2; gap > 0; gap /= 2) {
        cout << " >>> INTERVALO (gap) ACTUAL = " << gap << " <<<" << endl;
        for (int i = gap; i < n; i += 1) {
            int temp = arr[i];
            int j;
            for (j = i; j >= gap && arr[j - gap] > temp; j -= gap) {
                arr[j] = arr[j - gap];
            }
            arr[j] = temp;
        }
        cout << "   -> Estado tras este gap:  ";
        mostrarArreglo(arr, n);
        cout << "\n--------------------------------------------------" << endl;
    }
    cout << " RESULTADO FINAL: ";
    mostrarArreglo(arr, n);
    cout << "\n==================================================\n" << endl;
}

// Funciones auxiliares para QuickSort
int particion(int arr[], int bajo, int alto, int n) {
    int pivote = arr[alto];
    cout << "    [Particion] Pivote elegido = " << pivote << " (Rango: indices " << bajo << " al " << alto << ")" << endl;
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
    
    cout << "    -> Arreglo tras particion: ";
    mostrarArreglo(arr, n);
    cout << endl;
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
    cout << "\n==================================================" << endl;
    cout << "       PRUEBA DE ESCRITORIO: ORDENAMIENTO RAPIDO" << endl;
    cout << "==================================================" << endl;
    cout << " Estado inicial: ";
    mostrarArreglo(arr, n);
    cout << "\n--------------------------------------------------" << endl;
    
    if (n > 0) {
        quickSortRecursivo(arr, 0, n - 1, n);
    }
    
    cout << "--------------------------------------------------" << endl;
    cout << " RESULTADO FINAL: ";
    mostrarArreglo(arr, n);
    cout << "\n==================================================\n" << endl;
}

int main() {
    int n;
    int original[100];

    cout << "========================================" << endl;
    cout << "   PROGRAMA DE PRUEBAS DE ESCRITORIO" << endl;
    cout << "========================================" << endl;
    cout << "Ingrese la cantidad de elementos (max 100): ";
    cin >> n;

    if (n <= 0 || n > 100) {
        cout << "Cantidad invalida." << endl;
        return 0;
    }

    cout << "Ingrese los " << n << " numeros separados por espacio o enter:" << endl;
    for (int i = 0; i < n; i++) {
        cin >> original[i];
    }

    int opcion;
    do {
        int trabajo[100];

        cout << "\n=================== MENU PRINCIPAL ===================" << endl;
        cout << " Arreglo guardado actual: ";
        mostrarArreglo(original, n);
        cout << "\n------------------------------------------------------" << endl;
        cout << " 1. Ver Prueba de Escritorio: Seleccion" << endl;
        cout << " 2. Ver Prueba de Escritorio: Burbuja" << endl;
        cout << " 3. Ver Prueba de Escritorio: Insercion" << endl;
        cout << " 4. Ver Prueba de Escritorio: Insercion con Incremento" << endl;
        cout << " 5. Ver Prueba de Escritorio: Ordenamiento Rapido" << endl;
        cout << " 6. Cambiar datos del arreglo original" << endl;
        cout << " 7. Salir" << endl;
        cout << "------------------------------------------------------" << endl;
        cout << " Seleccione una opcion: ";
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
                cout << "\nIngrese la nueva cantidad de elementos (max 100): ";
                cin >> n;
                if (n > 0 && n <= 100) {
                    cout << "Ingrese los " << n << " numeros:" << endl;
                    for (int i = 0; i < n; i++) {
                        cin >> original[i];
                    }
                } else {
                    cout << "Cantidad no valida." << endl;
                }
                break;
            case 7:
                cout << "\n¡Gracias por usar el programa! Saliendo..." << endl;
                break;
            default:
                cout << "\nOpcion no valida. Intente de nuevo." << endl;
        }

    } while (opcion != 7);

    return 0;
}
