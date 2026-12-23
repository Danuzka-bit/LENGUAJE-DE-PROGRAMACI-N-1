#include <iostream>
using namespace std;
 
const int N = 8;
 
void procesar(int nota[], string titulo) {
    int comparaciones = 0, intercambios = 0, pasadas = 0;
    bool hayCambios;
 
    // Burbuja descendente (mayor a menor) con bandera
    for (int i = 0; i < N - 1; i++) {
        hayCambios = false;
        pasadas++;
        for (int j = 0; j < N - 1 - i; j++) {
            comparaciones++;
            if (nota[j] < nota[j + 1]) {
                int aux = nota[j];
                nota[j] = nota[j + 1];
                nota[j + 1] = aux;
                intercambios++;
                hayCambios = true;
            }
        }
        if (!hayCambios) break;   // ya no hay cambios: detener
    }
 
    int suma = 0, aprobados = 0;
    for (int i = 0; i < N; i++) {
        suma += nota[i];
        if (nota[i] >= 11) aprobados++;
    }
    double promedio = (double)suma / N;
 
    cout << "\n=== " << titulo << " ===" << endl;
    cout << "RANKING (mayor a menor):" << endl;
    for (int i = 0; i < N; i++)
        cout << "  Puesto " << i + 1 << ": " << nota[i] << endl;
    cout << "Promedio   : " << promedio << endl;
    cout << "Aprobaron  : " << aprobados << " de " << N << endl;
    cout << "Desaprobaron: " << N - aprobados << endl;
    cout << "Comparaciones: " << comparaciones << endl;
    cout << "Intercambios : " << intercambios << endl;
    cout << "Pasadas      : " << pasadas << endl;
}
 
int main() {
    int notas[N], mejor[N], peor[N];
 
    cout << "Ingrese las " << N << " notas del salon: ";
    for (int i = 0; i < N; i++) cin >> notas[i];
 
    cout << "Ingrese " << N << " notas ya ordenadas (mejor caso): ";
    for (int i = 0; i < N; i++) cin >> mejor[i];
 
    cout << "Ingrese " << N << " notas al reves (peor caso): ";
    for (int i = 0; i < N; i++) cin >> peor[i];
 
    procesar(notas, "ESCENARIO 1: Notas originales");
    procesar(mejor, "ESCENARIO 2: Mejor caso");
    procesar(peor,  "ESCENARIO 3: Peor caso");
 
    return 0;
}

