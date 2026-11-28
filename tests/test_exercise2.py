import os
import sqlite3
import subprocess

import pytest

import exercise2
from exercise2 import *


# bug report 1
def test_r1_is_passing_with_grade_5():
    assert is_passing(5) == True


# bug report 2
def test_r2_valid_password_with_exactly_8_characters():
    assert is_valid_password("abcdefg1") == True


# bug report 3
def test_r3_clamp_function():
    assert clamp(3, 0, 5) == 3
