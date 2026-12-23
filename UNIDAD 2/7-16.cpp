#include <iostream>
#include <fstream>
#include <string>
using namespace std;

int main() {
    ifstream entrada("datos.txt");
    string linea;

    if (!entrada) {
        cout << "Error";
        return 1;
    }

    while (getline(entrada, linea)) {
        cout << linea << endl;
    }
    entrada.close();
    return 0;
}
