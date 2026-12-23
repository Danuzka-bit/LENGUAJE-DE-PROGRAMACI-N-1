#include <iostream>

using namespace std;

suma(int n){

    if (n==0)
      return 1;
    else
      return suma(n-1)+n;
 }    
int main ()
{
   cout << "Hello world" << endl;
   int n;
   
   cout << "Ingrese un numero entero y positivo n: ";
   cin >> n;
   
   cout << "La suma de 1+2+3+..+ " << n << " es :" << suma(n) << endl;
   
   return 0;
   
}


 
