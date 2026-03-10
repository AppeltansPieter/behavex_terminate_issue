#include <exception>

extern "C" void fun() {
	std::terminate();
}
