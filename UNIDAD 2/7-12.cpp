#include <iostream>
#include <cctype>
using namespace std;

int main() {
    cout << "Hello world!" << endl;
    string texto;
    cout << "Escriba una frase: ";
    getline (cin , texto);
    int vocales=0, consonantes=0, digitos=0, espacios=0;
    for (char c : texto){
    	char m = tolower(c);
    	if (isalpha (c)) {
    		if (m=='a' || m=='e' || m=='i' || m=='o' || m=='u')
			    vocales++;
		    else
		        consonantes++;
       }	
	} 
	cout << "Vocales " << vocales << endl;
	cout << "Consonantes" << consonantes << endl;
	return 0; 
}
	
