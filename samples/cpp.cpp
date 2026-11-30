#include <iostream>
#include <string>

struct Cup {
    std::string flavor;
    int shots{2};
};

int main() {
    const Cup cup{"Lungo", 2};
    std::cout << cup.flavor << ": " << cup.shots << '\n';
    return 0;
}
