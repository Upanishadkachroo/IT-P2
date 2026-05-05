#include <iostream>
using namespace std;

int main() {
    cout << "A B | A AND (B OR NOT A)\n";

    for (int A = 0; A <= 1; A++) {
        for (int B = 0; B <= 1; B++) {
            int result = A && (B || !A);
            cout << A << " " << B << " | " << result << endl;
        }
    }
    return 0;
}

// A ∧ (B ∨ ¬A)