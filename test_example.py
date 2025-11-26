"""
Example usage of the Asian Names Module
"""

import sys
import io

# Set UTF-8 encoding for Windows console
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import name

# Test Bangladesh (as requested in the user's example)
print("=== Bangladesh Names ===")
for i in range(5):
    print(f"{name.BDFirstname()} {name.BDLastname()}")

print("\n=== China Names ===")
for i in range(5):
    print(f"{name.CNFirstname()} {name.CNLastname()}")

print("\n=== Japan Names ===")
for i in range(5):
    print(f"{name.JPFirstname()} {name.JPLastname()}")

print("\n=== India Names ===")
for i in range(5):
    print(f"{name.INFirstname()} {name.INLastname()}")

print("\n=== Saudi Arabia Names ===")
for i in range(5):
    print(f"{name.SAFirstname()} {name.SALastname()}")

print("\n=== Turkey Names ===")
for i in range(5):
    print(f"{name.TRFirstname()} {name.TRLastname()}")

print("\n=== Mix of Asian Countries ===")
countries = [
    ('BD', 'Bangladesh'),
    ('CN', 'China'),
    ('JP', 'Japan'),
    ('KR', 'South Korea'),
    ('TH', 'Thailand'),
    ('VN', 'Vietnam'),
    ('IN', 'India'),
    ('PK', 'Pakistan'),
    ('TR', 'Turkey'),
    ('SA', 'Saudi Arabia'),
]

for code, country_name in countries:
    firstname_func = getattr(name, f"{code}Firstname")
    lastname_func = getattr(name, f"{code}Lastname")
    full_name = f"{firstname_func()} {lastname_func()}"
    print(f"{country_name:20} : {full_name}")

print("\n=== Random Names (name.random()) ===")
print("Generates random names from randomly selected countries:\n")
for i in range(10):
    firstname, lastname, country_code = name.random()
    print(f"{i+1}. {firstname} {lastname} (from {country_code})")

