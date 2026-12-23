#include <iostream>
using namespace std;

int main ()
{
	cout << "Hello world" << endl;
	string nombre;
	int edad;
	cout << "Ingrese su edad: ";
	cin >> edad;
	cin.ignore();
	
	cout << "Ingrese su nombre completo: ";
	getline (cin , nombre);
	
	cout << "Hola " << nombre << " tienes " << edad << " anios "  << endl;
	
	return 0;
}

