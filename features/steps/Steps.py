from behave import when, then, given
import sys
from time import sleep
import ctypes
import os


@given("Something")
def something(context):
    pass


@when("crashes")
def crashes(context):
    libpath = os.path.join(os.getcwd(), "libfun.so")
    lib = ctypes.CDLL(libpath)

    lib.fun.restype = None
    lib.fun.argtypes = []

    lib.fun()


@when("not crashes")
def not_crashes(context):
    sleep(5)
    pass

@then("check")
def check(context):
    assert True
