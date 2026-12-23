
#include <iostream>
#include <iomanip>
#include <string>
using namespace std;

const int N = 7;

string dias[N] = {
    "Lunes", "Martes", "Miercoles",
    "Jueves", "Viernes", "Sabado", "Domingo"
};

// Funcion para mostrar un arreglo
void mostrar(int v[], int n) {
    for (int i = 0; i < n; i++) {
        cout << v[i] << " ";
    }
    cout << endl;
}

// Metodo de ordenamiento por seleccion
void seleccion(int v[], int n, int &comp, int &inter) {
    comp = 0;
    inter = 0;

    for (int i = 0; i < n - 1; i++) {
        int mayor = i;

        for (int j = i + 1; j < n; j++) {
            comp++;

            if (v[j] > v[mayor]) {
                mayor = j;
            }
        }

        if (mayor != i) {
            int aux = v[i];
            v[i] = v[mayor];
            v[mayor] = aux;
            inter++;
        }
    }
}

// Metodo de ordenamiento por insercion
void insercion(int v[], int n, int &comp, int &mov) {
    comp = 0;
    mov = 0;

    for (int i = 1; i < n; i++) {
        int aux = v[i];
        int j = i - 1;

        while (j >= 0) {
            comp++;

            if (v[j] < aux) {
                v[j + 1] = v[j];
                mov++;
                j--;
            } else {
                break;
            }
        }

        v[j + 1] = aux;
        mov++;
    }
}

// Calcular total
int calcularTotal(int v[], int n) {
    int total = 0;

    for (int i = 0; i < n; i++) {
        total += v[i];
    }

    return total;
}

// Calcular promedio
float calcularPromedio(int total, int n) {
    return (float)total / n;
}

// Contar gastos por encima del promedio
int contarEncima(int v[], int n, float promedio) {
    int contador = 0;

    for (int i = 0; i < n; i++) {
        if (v[i] > promedio) {
            contador++;
        }
    }

    return contador;
}

// Busqueda secuencial del gasto mayor
int busquedaSecuencial(int v[], int n, int mayor) {
    for (int i = 0; i < n; i++) {
        if (v[i] == mayor) {
            return i;
        }
    }

    return -1;
}

int main() {
    int gastos[N] = {12, 5, 20, 8, 15, 3, 10};

    int total;
    float promedio;

    int comparacionesS, intercambios;
    int comparacionesI, movimientos;

    cout << "====================================\n";
    cout << "     CONTROL DE GASTOS SEMANALES\n";
    cout << "====================================\n";

    cout << "\nGastos originales:\n";
    mostrar(gastos, N);

    // 1. Total y promedio
    total = calcularTotal(gastos, N);
    promedio = calcularPromedio(total, N);

    cout << "\n1. CALCULO DE GASTOS\n";
    cout << "Total gastado: S/ " << total << endl;
    cout << "Promedio diario: S/ "
         << fixed << setprecision(2) << promedio << endl;

    cout << "Dias por encima del promedio:\n";

    for (int i = 0; i < N; i++) {
        if (gastos[i] > promedio) {
            cout << dias[i] << ": S/ " << gastos[i] << endl;
        }
    }

    cout << "Cantidad de dias: "
         << contarEncima(gastos, N, promedio) << endl;

    // 2. Busqueda secuencial
    int mayor = gastos[0];

    for (int i = 1; i < N; i++) {
        if (gastos[i] > mayor) {
            mayor = gastos[i];
        }
    }

    int posicion = busquedaSecuencial(gastos, N, mayor);

    cout << "\n2. BUSQUEDA SECUENCIAL\n";
    cout << "Gasto mas alto: S/ " << mayor << endl;
    cout << "Dia: " << dias[posicion] << endl;
    cout << "Posicion: " << posicion + 1 << endl;

    // 3. Ordenamiento por seleccion
    int v1[N];

    for (int i = 0; i < N; i++) {
        v1[i] = gastos[i];
    }

    seleccion(v1, N, comparacionesS, intercambios);

    cout << "\n3. ORDENAMIENTO POR SELECCION\n";
    cout << "De mayor a menor:\n";
    mostrar(v1, N);

    cout << "Comparaciones: " << comparacionesS << endl;
    cout << "Intercambios: " << intercambios << endl;

    // 4. Ordenamiento por insercion
    int v2[N];

    for (int i = 0; i < N; i++) {
        v2[i] = gastos[i];
    }

    insercion(v2, N, comparacionesI, movimientos);

    cout << "\n4. ORDENAMIENTO POR INSERCION\n";
    mostrar(v2, N);

    cout << "Comparaciones: " << comparacionesI << endl;
    cout << "Movimientos: " << movimientos << endl;

    // 5. Escenarios extra
    cout << "\n5. ESCENARIOS EXTRA\n";

    // Escenario A: ya ordenado
    int ordenado[N] = {20, 15, 12, 10, 8, 5, 3};

    cout << "\nESCENARIO A: YA ORDENADO\n";
    mostrar(ordenado, N);

    int a1[N], a2[N];

    for (int i = 0; i < N; i++) {
        a1[i] = ordenado[i];
        a2[i] = ordenado[i];
    }

    seleccion(a1, N, comparacionesS, intercambios);
    insercion(a2, N, comparacionesI, movimientos);

    cout << "Seleccion -> Comparaciones: "
         << comparacionesS
         << " | Intercambios: " << intercambios << endl;

    cout << "Insercion -> Comparaciones: "
         << comparacionesI
         << " | Movimientos: " << movimientos << endl;

    // Escenario B: invertido
    int invertido[N] = {3, 5, 8, 10, 12, 15, 20};

    cout << "\nESCENARIO B: INVERTIDO\n";
    mostrar(invertido, N);

    int b1[N], b2[N];

    for (int i = 0; i < N; i++) {
        b1[i] = invertido[i];
        b2[i] = invertido[i];
    }

    seleccion(b1, N, comparacionesS, intercambios);
    insercion(b2, N, comparacionesI, movimientos);

    cout << "Seleccion -> Comparaciones: "
         << comparacionesS
         << " | Intercambios: " << intercambios << endl;

    cout << "Insercion -> Comparaciones: "
         << comparacionesI
         << " | Movimientos: " << movimientos << endl;

    cout << "\n====================================\n";
    cout << "          FIN DEL PROGRAMA\n";
    cout << "====================================\n";

    return 0;
}

