#include <iostream>
using namespace std;

int main() {
    cout << "Hello world!" << endl;
    string correo = "marelyapaza@est.unap.edu.pe";

    cout << "Longitud: " << correo.length() << endl;
    cout << "Primer caracter: " << correo[0] << endl;
    cout << "Ultimo caracter: " << correo[correo.length() - 1] << endl;

    size_t pos = correo.find('@');
    if (pos != string::npos) {
        string usuario = correo.substr(0, pos);
        string dominio = correo.substr(pos + 1);
        cout << "Usuario: " << usuario << endl;
        cout << "Dominio: " << dominio << endl;
    }

    string saludo = "Hola";
    saludo = saludo + ", " + "mundo";
    saludo += "!";
    cout << saludo << endl;
    
    string frase= "Me gusta Python";
    frase.replace(frase.find("Python"),6,"C++");
    cout << frase << endl;
    
    frase.insert(9, "mucho ") ;
    cout << frase << endl;
    
    frase.erase(9,6);
    cout << frase << endl;
    

    return 0;
}
