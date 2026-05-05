// A ∧ (B ∨ ¬A)
#include <iostream>
using namespace std;

int main() {
    cout << "A B | A->B\n";

    for (int A = 0; A <= 1; A++) {
        for (int B = 0; B <= 1; B++) {
            int implication = (!A || B);
            cout << A << " " << B << " | " << implication << endl;
        }
    }
    return 0;
}