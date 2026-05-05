#include <iostream>
using namespace std;

int main() {
    cout << "A B | AND OR XOR\n";

    for (int A = 0; A <= 1; A++) {
        for (int B = 0; B <= 1; B++) {
            cout << A << " " << B << " | "
                 << (A && B) << "   "
                 << (A || B) << "   "
                 << (A ^ B) << endl;
        }
    }
    return 0;
}