// A ↔ B = (A == B)
#include <iostream>
using namespace std;

int main() {
    cout << "A B | A<->B\n";

    for (int A = 0; A <= 1; A++) {
        for (int B = 0; B <= 1; B++) {
            int equiv = (A == B);
            cout << A << " " << B << " | " << equiv << endl;
        }
    }
    return 0;
}