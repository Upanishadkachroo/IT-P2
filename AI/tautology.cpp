#include <iostream>
using namespace std;

int main() {
    bool isTautology = true;

    for (int A = 0; A <= 1; A++) {
        int result = (A || !A);

        if (result == 0)
            isTautology = false;
    }

    if (isTautology)
        cout << "Tautology\n";
    else
        cout << "Not Tautology\n";

    return 0;
}

// A OR NOT A