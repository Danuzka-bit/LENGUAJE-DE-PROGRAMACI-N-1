#include <iostream>
using namespace std;

int main ()
{
	cout << "Hello world!" << endl;
	string correo = "marelyapaza@est.unap.edu.pe";
	
	cout << "Longitud: " << correo.length() << endl;
	cout << "Primer caracter " << correo[0]<< endl;
	cout << "Ultimo caracter " << correo[correo.length() -1] << endl;
	return 0;
}

