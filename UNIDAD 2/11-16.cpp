#include <iostream>
#include <fstream>
#include <string>
#include <iomanip>
using namespace std;

int main() {
	
	cout << "Hello world!" << endl;
	ofstream salida("notas.txt");
	if (!salida) {
		cout << "No se pudo crear el archivo "<< endl;
		return 1;
	}
	salida << "Licia 20" << endl;
	salida << "Juan Carlos 19" << endl;
	salida << "Leo 15" << endl;
	salida.close();
	
	//2. Leer el archivo linea por linea
	ifstream entrada("notas.txt");

    if (!entrada) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }
    string linea;
    int numlin = 0;

    cout << "\n" << left << setw(6) << "N." << setw(25) << "Fila" << endl;
    cout << "-------------------------------" << endl;

    while (getline(entrada, linea)) {
    	numlin++;
        cout << left << setw(6) << numlin << setw(25) << linea << endl;
    }
    entrada.close();
    
    //3. Agregar al final 
    ofstream agregar("notas.txt", ios::app);
    if (!agregar) {
        cout << "No se pudo abrir para agregar" << endl;
        return 1;
    }
    agregar << "Pedro 18" << endl;
    agregar.close();
    return 0;
}
