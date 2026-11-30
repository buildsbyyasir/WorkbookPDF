// Page-selection parser for WorkbookPDF batch workflows.
// Parses selectors such as "1-3,5,8-10"; PDF decoding/rendering remains the job of a PDF library.
// Build: g++ -std=c++20 -O2 -Wall -Wextra -pedantic page_range_parser.cpp -o page_range_parser
// Run:   ./page_range_parser 12 "1-3,5,8-10"
#include <algorithm>
#include <iostream>
#include <set>
#include <sstream>
#include <string>

int main(int argc, char** argv) {
    if (argc != 3) { std::cerr << "Usage: page_range_parser <total-pages> <selector>\n"; return 2; }
    int total = 0;
    try { total = std::stoi(argv[1]); } catch (...) { std::cerr << "Invalid page count\n"; return 2; }
    if (total < 1) { std::cerr << "Page count must be positive\n"; return 2; }
    std::set<int> pages;
    std::stringstream parts(argv[2]);
    std::string token;
    while (std::getline(parts, token, ',')) {
        const auto dash = token.find('-');
        try {
            const int first = std::stoi(token.substr(0, dash));
            const int last = dash == std::string::npos ? first : std::stoi(token.substr(dash + 1));
            if (first < 1 || last < first || last > total) {
                std::cerr << "Out-of-range or reversed selector: " << token << '\n'; return 1;
            }
            for (int page = first; page <= last; ++page) pages.insert(page);
        } catch (...) { std::cerr << "Invalid selector token: " << token << '\n'; return 1; }
    }
    if (pages.empty()) { std::cerr << "No pages selected\n"; return 1; }
    std::cout << "Selected " << pages.size() << " page(s): ";
    bool first = true;
    for (int page : pages) { if (!first) std::cout << ','; std::cout << page; first = false; }
    std::cout << '\n';
    return 0;
}
