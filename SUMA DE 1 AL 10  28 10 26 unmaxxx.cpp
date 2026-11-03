#include <iostream>
using namespace std;

int calcularSuma (int n);

int main ()
{
	cout <<"hello world"<<endl;
	int total = calcularSuma(10);
	cout << "la suma total del 1 al 10 es b:"<<total<<endl;
	
	return 0;
}
int calcularSuma(int n){
	int suma = 0;
	for(int i=1; i<=n; i++)
	    suma +-i;
	    return suma;
}
