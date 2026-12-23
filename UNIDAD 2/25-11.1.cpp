#include <iostream>

using namespace std;

int fibo(int n) {
    if (n <= 1) {
        return n;
    }
    return fibo(n - 1) + fibo(n - 2);
}

int main() {
    int n = 5;

    cout << "Posicion: ";
    for (int i = 0; i <= n; i++) {
        cout << i << (i < n ? ", " : "");
    }

    cout << "\nSerie:    ";
    for (int i = 0; i <= n; i++) {
        cout << fibo(i) << (i < n ? ", " : "");
    }
    cout << "\n\n";

    for (int i = n; i >= 2; i--) {
        int a = fibo(i - 1);
        int b = fibo(i - 2);
        cout << "Fibo(" << i << ") = fibo(" << (i - 1) << ") + fibo(" << (i - 2)
             << ") = " << a << " + " << b << " = " << (a + b) << endl;
    }

    cout << "Fibo(1) = 1" << endl;
    cout << "Fibo(0) = 0" << endl;
    cout << "Fibo(n) = fibo(n - 1) + fibo(n - 2)" << endl;

    return 0;
}
