// Independent exhaustive check of the ordinary rule from the prescribed seed.
// Compile with c++ -O3 -std=c++17 backtracking_scan.cpp -o backtracking_scan
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

class OddFactors {
public:
    explicit OddFactors(int limit) : least_(limit / 2 + 1) {
        for (int p = 3; p <= limit / p; p += 2) {
            if (!is_prime(p)) continue;
            for (long long m = 1LL * p * p; m <= limit; m += 2 * p) {
                auto& slot = least_[m / 2];
                if (slot == 0) slot = static_cast<std::uint16_t>(p);
            }
        }
    }

    bool is_prime(int odd) const { return odd > 1 && least_[odd / 2] == 0; }

    int first(int odd) const {
        int factor = least_[odd / 2];
        return factor == 0 ? odd : factor;
    }

private:
    std::vector<std::uint16_t> least_;
};

bool insert_new(std::vector<int>& seen, int p) {
    if (std::find(seen.begin(), seen.end(), p) != seen.end()) return false;
    seen.push_back(p);
    return true;
}

enum Outcome { least_succeeds, alternatives_succeed, exhausted };

Outcome check(int n, const OddFactors& sieve, std::vector<int>& seen) {
    int seed = 3;
    while (!sieve.is_prime(seed) || n % seed == 0) seed += 2;
    seen.clear();
    int p = seed;
    while (insert_new(seen, p)) {
        int m = n - p;
        if (sieve.is_prime(m)) return least_succeeds;
        p = sieve.first(m);
    }
    // Now expand every alternative from the least-factor path in breadth-first order.
    for (std::size_t i = 0; i < seen.size(); ++i) {
        int m = n - seen[i];
        if (sieve.is_prime(m)) return alternatives_succeed;
        while (m > 1) {
            int q = sieve.first(m);
            insert_new(seen, q);
            do { m /= q; } while (m % q == 0);
        }
    }
    return exhausted;
}

int main(int argc, char** argv) {
    char* end = nullptr;
    long arg = argc == 2 ? std::strtol(argv[1], &end, 10) : 120000000;
    if (argc > 2 || (argc == 2 && (*end || end == argv[1])) || arg < 8 || arg > 1000000000) {
        std::cerr << "Use an integer limit from 8 to 1000000000.\n";
        return 1;
    }
    int limit = static_cast<int>(arg);
    OddFactors sieve(limit);
    std::vector<int> seen;
    long long counts[3] = {};
    for (int n = 8; n <= limit; n += 2) {
        Outcome result = check(n, sieve, seen);
        ++counts[result];
        if (result == exhausted) std::cout << "exhausted " << n << " size " << seen.size() << '\n';
    }
    std::cout << "limit " << limit << ", least " << counts[least_succeeds]
              << ", rescued " << counts[alternatives_succeed] << ", exhausted " << counts[exhausted] << '\n';
}
