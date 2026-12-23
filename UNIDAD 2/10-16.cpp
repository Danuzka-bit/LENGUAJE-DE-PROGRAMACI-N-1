#include <iostream>
#include <fstream>
#include <string>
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
    int numlin=0;
    while (getline(entrada, linea)) {
    	numlin++;
        cout << numlin << " : " << linea << endl ;
    }
    entrada.close();
    
    //3. Agregar al final 
    ofstream agregar("notas.txt", 
	                             ios :: app);
    agregar << "Pedro 18" << endl;
    agregar.close();
    return 0;
}
