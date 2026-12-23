#include <iostream>
#include <string>
using namespace std;

int main() {
    const int N = 8;

    string platosBase[N] = {
        "Aji de gallina",
        "Chairo",
        "Trucha frita",
        "Lomo saltado",
        "Sopa de quinua",
        "Pollo broaster",
        "Cuy chactado",
        "Tallarin saltado"
    };
    int preciosBase[N] = {8, 5, 12, 10, 4, 9, 25, 7};
    int unidadesBase[N] = {45, 60, 25, 50, 70, 40, 8, 30};

    // Ejecutamos los 3 escenarios:
    // 1 = Datos originales del enunciado
    // 2 = Escenario ya ordenado (mejor caso)
    // 3 = Escenario invertido (peor caso)
    for (int escenario = 1; escenario <= 3; escenario++) {
        string plato[N];
        int precio[N];
        int unidades[N];
        int ingreso[N];

        for (int i = 0; i < N; i++) {
            plato[i] = platosBase[i];
            precio[i] = preciosBase[i];
            unidades[i] = unidadesBase[i];
            ingreso[i] = precio[i] * unidades[i];
        }

        // Ordenamiento burbuja con bandera (mayor a menor ingreso;
        // si empatan en ingreso, mayor unidades primero)
        int comparaciones = 0;
        int intercambios = 0;
        int pasadas = 0;
        int bandera = 1;

        for (int i = 0; i < N - 1 && bandera == 1; i++) {
            bandera = 0;
            pasadas++;
            for (int j = 0; j < N - 1 - i; j++) {
                comparaciones++;
                int debeCambiar = 0;
                if (ingreso[j] < ingreso[j + 1]) {
                    debeCambiar = 1;
                } else if (ingreso[j] == ingreso[j + 1] && unidades[j] < unidades[j + 1]) {
                    debeCambiar = 1;
                }

                if (debeCambiar == 1) {
                    string tempPlato = plato[j];
                    plato[j] = plato[j + 1];
                    plato[j + 1] = tempPlato;

                    int tempPrecio = precio[j];
                    precio[j] = precio[j + 1];
                    precio[j + 1] = tempPrecio;

                    int tempUnid = unidades[j];
                    unidades[j] = unidades[j + 1];
                    unidades[j + 1] = tempUnid;

                    int tempIng = ingreso[j];
                    ingreso[j] = ingreso[j + 1];
                    ingreso[j + 1] = tempIng;

                    intercambios++;
                    bandera = 1;
                }
            }
        }

        // Si es escenario 2 (mejor caso), volvemos a correr burbuja sobre el ya ordenado
        if (escenario == 2) {
            comparaciones = 0;
            intercambios = 0;
            pasadas = 0;
            bandera = 1;
            for (int i = 0; i < N - 1 && bandera == 1; i++) {
                bandera = 0;
                pasadas++;
                for (int j = 0; j < N - 1 - i; j++) {
                    comparaciones++;
                    int debeCambiar = 0;
                    if (ingreso[j] < ingreso[j + 1]) {
                        debeCambiar = 1;
                    } else if (ingreso[j] == ingreso[j + 1] && unidades[j] < unidades[j + 1]) {
                        debeCambiar = 1;
                    }
                    if (debeCambiar == 1) {
                        string tempPlato = plato[j]; plato[j] = plato[j + 1]; plato[j + 1] = tempPlato;
                        int tempPrecio = precio[j]; precio[j] = precio[j + 1]; precio[j + 1] = tempPrecio;
                        int tempUnid = unidades[j]; unidades[j] = unidades[j + 1]; unidades[j + 1] = tempUnid;
                        int tempIng = ingreso[j]; ingreso[j] = ingreso[j + 1]; ingreso[j + 1] = tempIng;
                        intercambios++;
                        bandera = 1;
                    }
                }
            }
        }

        // Si es escenario 3 (peor caso), invertimos el ranking ordenado y lo ordenamos de nuevo
        if (escenario == 3) {
            for (int i = 0; i < N / 2; i++) {
                int k = N - 1 - i;
                string tempPlato = plato[i]; plato[i] = plato[k]; plato[k] = tempPlato;
                int tempPrecio = precio[i]; precio[i] = precio[k]; precio[k] = tempPrecio;
                int tempUnid = unidades[i]; unidades[i] = unidades[k]; unidades[k] = tempUnid;
                int tempIng = ingreso[i]; ingreso[i] = ingreso[k]; ingreso[k] = tempIng;
            }

            comparaciones = 0;
            intercambios = 0;
            pasadas = 0;
            bandera = 1;
            for (int i = 0; i < N - 1 && bandera == 1; i++) {
                bandera = 0;
                pasadas++;
                for (int j = 0; j < N - 1 - i; j++) {
                    comparaciones++;
                    int debeCambiar = 0;
                    if (ingreso[j] < ingreso[j + 1]) {
                        debeCambiar = 1;
                    } else if (ingreso[j] == ingreso[j + 1] && unidades[j] < unidades[j + 1]) {
                        debeCambiar = 1;
                    }
                    if (debeCambiar == 1) {
                        string tempPlato = plato[j]; plato[j] = plato[j + 1]; plato[j + 1] = tempPlato;
                        int tempPrecio = precio[j]; precio[j] = precio[j + 1]; precio[j + 1] = tempPrecio;
                        int tempUnid = unidades[j]; unidades[j] = unidades[j + 1]; unidades[j + 1] = tempUnid;
                        int tempIng = ingreso[j]; ingreso[j] = ingreso[j + 1]; ingreso[j + 1] = tempIng;
                        intercambios++;
                        bandera = 1;
                    }
                }
            }
        }

        cout << "===============================================" << endl;
        if (escenario == 1) cout << "ESCENARIO 1: DATOS DEL ENUNCIADO" << endl;
        if (escenario == 2) cout << "ESCENARIO 2: MEJOR CASO (YA ORDENADO)" << endl;
        if (escenario == 3) cout << "ESCENARIO 3: PEOR CASO (INVERTIDO)" << endl;
        cout << "===============================================" << endl;

        cout << "Ranking de platos:" << endl;
        for (int i = 0; i < N; i++) {
            cout << (i + 1) << ". " << plato[i]
                 << " | Precio: S/ " << precio[i]
                 << " | Unid: " << unidades[i]
                 << " | Ingreso: S/ " << ingreso[i] << endl;
        }

        if (escenario == 1) {
            int ingresoTotal = 0;
            int unidadesTotales = 0;
            int idxMasVendido = 0;

            for (int i = 0; i < N; i++) {
                ingresoTotal += ingreso[i];
                unidadesTotales += unidades[i];
                if (unidades[i] > unidades[idxMasVendido]) {
                    idxMasVendido = i;
                }
            }

            double promedio = (double)ingresoTotal / N;
            int superanPromedio = 0;
            for (int i = 0; i < N; i++) {
                if (ingreso[i] > promedio) {
                    superanPromedio++;
                }
            }

            cout << "\n--- Estadisticas ---" << endl;
            cout << "Ingreso total: S/ " << ingresoTotal << endl;
            cout << "Ingreso promedio: S/ " << promedio << endl;
            cout << "Platos que superan el promedio: " << superanPromedio << endl;
            cout << "Unidades totales vendidas: " << unidadesTotales << endl;
            cout << "Plato mas vendido: " << plato[idxMasVendido]
                 << " (" << unidades[idxMasVendido] << " unidades)" << endl;

            // Busqueda secuencial (a) por nombre: uno existente y uno inexistente
            string buscado1 = "Chairo";
            int pos1 = -1;
            for (int i = 0; i < N; i++) {
                if (plato[i] == buscado1) {
                    pos1 = i + 1;
                    break;
                }
            }
            if (pos1 != -1) {
                cout << "Busqueda '" << buscado1 << "': puesto #" << pos1 << endl;
            } else {
                cout << "Busqueda '" << buscado1 << "': no encontrado" << endl;
            }

            string buscado2 = "Ceviche";
            int pos2 = -1;
            for (int i = 0; i < N; i++) {
                if (plato[i] == buscado2) {
                    pos2 = i + 1;
                    break;
                }
            }
            if (pos2 != -1) {
                cout << "Busqueda '" << buscado2 << "': puesto #" << pos2 << endl;
            } else {
                cout << "Busqueda '" << buscado2 << "': no encontrado" << endl;
            }

            // Busqueda secuencial (b): primer plato con ingreso < S/ 250
            int idxMenor250 = -1;
            for (int i = 0; i < N; i++) {
                if (ingreso[i] < 250) {
                    idxMenor250 = i;
                    break;
                }
            }
            if (idxMenor250 != -1) {
                cout << "Primer plato con ingreso < S/ 250: " << plato[idxMenor250]
                     << " (puesto #" << (idxMenor250 + 1) << ", S/ " << ingreso[idxMenor250] << ")" << endl;
            }
        }

        cout << "\n--- Trabajo del algoritmo ---" << endl;
        cout << "Pasadas: " << pasadas << endl;
        cout << "Comparaciones: " << comparaciones << endl;
        cout << "Intercambios: " << intercambios << endl << endl;
    }

    return 0;
}
