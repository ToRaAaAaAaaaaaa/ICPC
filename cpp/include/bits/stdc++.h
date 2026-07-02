#ifndef ICPC2026_BITS_STDCXX_H
#define ICPC2026_BITS_STDCXX_H
// Local shim so <bits/stdc++.h> works with Apple clang (libc++),
// which does not ship the GCC libstdc++ convenience header.
// Compile with:  -I .../icpc2026/cpp/include

// C++ I/O & strings
#include <iostream>
#include <iomanip>
#include <sstream>
#include <fstream>
#include <string>
#include <string_view>

// Containers
#include <vector>
#include <array>
#include <deque>
#include <list>
#include <forward_list>
#include <stack>
#include <queue>
#include <set>
#include <map>
#include <unordered_set>
#include <unordered_map>
#include <bitset>
#include <tuple>
#include <utility>
#include <span>

// Algorithms / numerics
#include <algorithm>
#include <numeric>
#include <functional>
#include <iterator>
#include <random>
#include <complex>
#include <valarray>

// Math / limits / types
#include <cmath>
#include <cstdlib>
#include <cstdio>
#include <cstring>
#include <cstdint>
#include <cctype>
#include <climits>
#include <cfloat>
#include <cassert>
#include <ctime>
#include <limits>
#include <type_traits>
#include <chrono>
#include <memory>
#include <optional>
#include <variant>
#include <initializer_list>

#endif  // ICPC2026_BITS_STDCXX_H
