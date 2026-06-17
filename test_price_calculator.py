import pytest
from price_calculator import (
    calculate_discount, calculate_tax,             caculate_shipping, calculate_total, 
) 

# Tests for calculate_discount
def test_calculate_discount_zero():
    assert calculate_discount(100.0, 0.0) == 100.0

def test_calculate_discount_full():
    assert calculate_discount(100.0, 1.0) == 0.0

def test_calculate_discount_standard():
    assert calculate_discount(100.0, 0.2) == 80.0


# Tests for calculate_tax
def test_calculate_tax_zero():
    assert calculate_tax(100.0, 0.0) == 0.0

def test_calculate_tax_standard():
    assert calculate_tax(100.0, 0.06) == 6.0

def test_calculate_tax_high():
    assert calculate_tax(50.0, 0.1) == 5.0


# Tests for calculate_total
def test_calculate_total_no_discount_no_tax_free_shipping():
    # price 60, qty 1, discount 0, tax 0, threshold 50
    # subtotal = 60 * 1 = 60
    # tax = 60 * 0 = 0
    # shipping = 0 (60 >= 50)
    # total = 60
    assert calculate_total(60.0, 1, 0.0, 0.0, 50.0) == 60.0

def test_calculate_total_with_discount_and_tax():
    # price 100, qty 1, discount 0.1, tax 0.05, threshold 200
    # subtotal = 100 * 0.9 = 90
    # tax = 90 * 0.05 = 4.5
    # shipping = 5 (94.5 < 200)
    # total = 94.5 + 5 = 99.5
    assert calculate_total(100.0, 1, 0.1, 0.05, 200.0) == 99.5


# Tests for caculate_shipping
def test_caculate_shipping_free():
    assert caculate_shipping(50.0, 50.0) == 0.0
    assert caculate_shipping(100.0, 50.0) == 0.0

def test_caculate_shipping_fee():
    assert caculate_shipping(49.99, 50.0) == 5.0
    assert caculate_shipping(0.0, 50.0) == 5.0

