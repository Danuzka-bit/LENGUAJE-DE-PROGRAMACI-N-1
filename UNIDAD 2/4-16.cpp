#include <iostream>
#include <cstring>
using namespace std;

int main() {
	char nombre[30];
	char apellidoPa[30];
	char apellidoMa[30];
	char completo [60];
	float nota;
	
	cout << "Nombre:  ";
	cin.getline(nombre, 30);
	cout << "Apellido Paterno: ";
	cin.getline(apellidoPa, 30);
	cout << "Apellido Materno: ";
	cin.getline(apellidoMa, 30);
	
	cout << "Nota";
	cin >> nota;
	
	cout << "Tu nombre tiene " << strlen(nombre) << " letras" << endl;
	
	strcpy(completo, nombre);      // completo = nombre
	strcat(completo, " ");         // completo= completo + " "
	strcat(completo, apellidoPa);    // completo = completo + apellido
	strcat(completo, " ");
	strcat(completo, apellidoMa);    
    cout << "Nombre completo: " << completo << endl;
    cout << "Tu nota es: " << nota << endl;

    if (strcmp(nombre, "Edith") == 0)
        cout << "Hola, Edith!" << endl;
    else
        cout << "No eres Edith" << endl;

    return 0;
}
