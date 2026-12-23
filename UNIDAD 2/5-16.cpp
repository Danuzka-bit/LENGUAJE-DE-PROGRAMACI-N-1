#include <iostream>
#include <cstring>
#include <iomanip>
using namespace std;

int main() {
    char nombre[30];
    char apellidoPa[30];
    char apellidoMa[30];
    char completo[60];
    int edad;

    cout << "Nombre: ";
    cin.getline(nombre, 30);
    cout << "Apellido Paterno: ";
    cin.getline(apellidoPa, 30);
    cout << "Apellido Materno: ";
    cin.getline(apellidoMa, 30);

    cout << "Edad: ";
    cin >> edad;

    cout << "Tu nombre tiene " << strlen(nombre) << " letras" << endl;

    strcpy(completo, nombre);         // completo = nombre
    strcat(completo, " ");            // completo = completo + " "
    strcat(completo, apellidoPa);     // completo = completo + apellidoPa
    strcat(completo, " ");            // completo = completo + " "
    strcat(completo, apellidoMa);     // completo = completo + apellidoMa

    cout << "Nombre completo: " << completo << endl;
    cout << "Tu edad: " << edad << endl;

    if (strcmp(nombre, "Edith") == 0)
        cout << "Hola, Edith!" << endl;
    else
        cout << "No eres Edith" << endl;

    cout << "\n";
    cout << left << setw(15) << "Nombre"
         << setw(18) << "A. Paterno"
         << setw(18) << "A. Materno"
         << setw(6)  << "Edad" << endl;

    cout << left << setw(15) << nombre
         << setw(18) << apellidoPa
         << setw(18) << apellidoMa
         << setw(6)  << edad << endl;

    return 0;
}
