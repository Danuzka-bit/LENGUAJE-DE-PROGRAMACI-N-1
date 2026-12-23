#include <iostream>
#include <string>
#include <algorithm>
#include <cctype>

using namespace std;

int main() {
    string s = "anita lava la tina";

    cout << count(s.begin(), s.end(), 'a') << "\n"; 
	// 3
    reverse(s.begin(), s.end());
    cout << s << "\n"; 
	// "ananab"
	transform(s.begin(), s.end(), s.begin(), ::toupper);
    cout << s << "\n"; 
	// "ANANAB"
    sort(s.begin(), s.end());
    cout << s << "\n"; 
	// "AAABNN"

    return 0;
}
