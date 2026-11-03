#include <iostream>
using namespace std;

void sumar(int a, int b);
void restar(int a, int b);
void multiplicar(int a, int b);
void dividir(int a, int b);

int main() {
    int a, b;

    cout << "CALCULADORA MODULAR" << endl;
    cout << "Ingrese el valor de a: ";
    cin >> a;
    cout << "Ingrese el valor de b: ";
    cin >> b;

    cout << "RESULTADOS" << endl;
    
    sumar(a, b);
    restar(a, b);
    multiplicar(a, b);
    dividir(a, b);

    return 0;
}
void sumar(int a, int b) {
    cout << "Suma: " << a + b << endl;
}
void restar(int a, int b) {
    cout << "Resta: " << a - b << endl;
}
void multiplicar(int a, int b) {
    cout << "Multiplicacion: " << a * b << endl;
}
void dividir(int a, int b) {
    if (b != 0) {
        cout << "Division: " << (float)a / b << endl;
    } else {
        cout << "Division: No se puede dividir entre cero." << endl;
    }
}
