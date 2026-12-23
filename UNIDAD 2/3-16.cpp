#include <iostream>
#include <cstring>
using namespace std;

int main() {
	char nombre[30];
	char apellido[30];
	char completo [60];
	
	cout << "Nombre:  ";
	cin.getline(nombre, 30);
	cout << "Apellido: ";
	cin.getline(apellido, 30);
	
	cout << "Tu nombre tiene " << strlen(nombre) << " letras" << endl;
	
	strcpy(completo, nombre);      // completo = nombre
	strcat(completo, " ");         // completo= completo + " "
	strcat(completo, apellido);    // completo = completo + apellido
    cout << "Nombre completo: " << completo << endl;

    if (strcmp(nombre, "Edith") == 0)
        cout << "Hola, Edith!" << endl;
    else
        cout << "No eres Edith" << endl;

    return 0;
}
