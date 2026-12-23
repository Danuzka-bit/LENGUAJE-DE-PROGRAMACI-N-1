#include <iostream>
#include <cctype>
using namespace std;

int main() {
    cout << "Hello world!" << endl;
    string texto;
    cout << "Escriba una frase: ";
    getline (cin , texto);
    int vocales=0, consonantes=0, digitos=0, espacios=0;
    for (int i = 0; i < texto.length(); i++){
    	char c = texto[i];
    	char m = tolower(c);
    	if (isalpha(c)) {
    		if (m=='a' || m=='e' || m=='i' || m=='o' || m=='u')
			    vocales++;
		    else
		        consonantes++;
	} else if (isdigit(c)) {
       	  digitos++;
       } else if (isspace(c)) {
       	  espacios++;
       }	
	} 
	cout << "Vocales: " << vocales << endl;
	cout << "Consonantes: " << consonantes << endl;
	cout << "Digitos: " << digitos << endl;
	cout << "Espacios " << espacios << endl;
	return 0; 
}
