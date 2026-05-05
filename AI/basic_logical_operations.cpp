#include <iostream>
using namespace std;

int main() {
    int A, B;

    cout << "Enter values of A and B (0 or 1): ";
    cin >> A >> B;

    cout << "A AND B: " << (A && B) << endl;
    cout << "A OR B: " << (A || B) << endl;
    cout << "NOT A: " << (!A) << endl;
    cout << "NOT B: " << (!B) << endl;
    cout << "A XOR B: " << (A ^ B) << endl;

    return 0;
}