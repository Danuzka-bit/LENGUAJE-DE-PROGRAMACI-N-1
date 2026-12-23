#include <iostream>
#include <fstream>

using namespace std;

int main() {
    ofstream salida("datos.txt",
	                ios :: app);
    if (!salida) {
        cout << "Error";
        return 1;
    }
    salida << "Marely Apaza" << endl;
    salida.close();
    return 0;
}
