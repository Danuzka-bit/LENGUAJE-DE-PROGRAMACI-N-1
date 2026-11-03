#include <iostream>
using namespace std;

//Variable grobal
int n;

//Prototipo de la funcion
void mostrarTabla(int);

int main (){
	cout <<"Ingreses un numero (1 a 9):";
	cin >> n;
	cout <<"/nTabla de multiplicardel"
	     <<n<< "/n";
	     mostrarTabla(n);
	     return 0;
}

//funcion que muestra la tabla de multiplicar
void mostrarTabla(int n){
	int i; //vatiable local
	for (i=1; i<=10; i++){
		cout <<n<<"x"<< i<<":"
		 <<n*1 << endl;   
	}
	
}

