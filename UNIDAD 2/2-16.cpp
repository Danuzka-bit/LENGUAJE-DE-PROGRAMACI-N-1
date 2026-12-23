#include <iostream>
#include <cctype>
using namespace std;

int main() {
    cout << "Hello world!" << endl;
    
    char saludo[5]={'H','o','l','a','\0'};
    char saludo2[]= "Hola";
    cout << saludo << endl;
    cout << saludo2 << endl;
    cout << "Tamaño en memoria: " << sizeof(saludo2) << endl;
    
    for(int i=0; saludo2[i]!='\0' ; i++)
       cout << "Casilla "<<i<<" : "<< saludo2[i] << endl;
    
    return 0;
}
