# Quick Start Guide

## Installation
Just import the module:
```python
import name
```

## Basic Usage

### 1. Get Random Name from Random Country (Easiest!)

```python
firstname, lastname, country = name.random()
print(f"{firstname} {lastname} from {country}")
```

**Example Output:**
```
မာမာ ကျော်စွာ from myanmar
```

### 2. Get Name from Specific Country

```python
# Bangladesh
print(name.BDFirstname())  # e.g., "আবদুল"
print(name.BDLastname())   # e.g., "আহমেদ"

# Full name
full_name = f"{name.BDFirstname()} {name.BDLastname()}"
print(full_name)  # e.g., "রহমান আহমেদ"
```

## Quick Examples

### Generate 10 Random Names

```python
import name

for i in range(10):
    firstname, lastname, country = name.random()
    print(f"{i+1}. {firstname} {lastname} ({country})")
```

**Output:**
```
1. နွယ် တင့် (myanmar)
2. Mary Ng (philippines)
3. سناء الحباش (palestine)
4. Amirah Ibrahim (brunei)
5. شیرین مظفری (iran)
6. רינת אזולאי (israel)
7. Phương Bùi (vietnam)
8. ທອງດີ ໄຊຍະວິໄລ (laos)
9. Irene Kyriacou (cyprus)
10. Дәулетжан Мырзахметов (kazakhstan)
```

### Generate Names from Specific Countries

```python
import name

# China
print(f"{name.CNFirstname()} {name.CNLastname()}")

# Japan
print(f"{name.JPFirstname()} {name.JPLastname()}")

# India
print(f"{name.INFirstname()} {name.INLastname()}")

# Saudi Arabia
print(f"{name.SAFirstname()} {name.SALastname()}")

# Turkey
print(f"{name.TRFirstname()} {name.TRLastname()}")
```

## All Country Codes

| Region | Countries |
|--------|-----------|
| **East Asia** | CN, JP, KR, KP, MN, TW |
| **Southeast Asia** | BN, KH, TL, ID, LA, MY, MM, PH, SG, TH, VN |
| **South Asia** | AF, BD, BT, IN, MV, NP, PK, LK |
| **Central Asia** | IR, KZ, KG, TJ, TM, UZ |
| **West Asia** | AM, AZ, BH, CY, GE, IQ, IL, JO, KW, LB, OM, PS, QA, SA, SY, TR, AE, YE |

## Function Format

### Random Function
- `name.random()` → Returns `(firstname, lastname, country_code)`

### Country-Specific Functions
- `name.{CC}Firstname()` → Returns a random first name
- `name.{CC}Lastname()` → Returns a random last name

Replace `{CC}` with the 2-letter country code (e.g., BD, CN, JP, IN, TR, SA, etc.)

## Common Examples

### Bangladesh
```python
name.BDFirstname()  # First name in Bangla
name.BDLastname()   # Last name in Bangla
```

### China
```python
name.CNFirstname()  # Chinese first name
name.CNLastname()   # Chinese last name
```

### Japan
```python
name.JPFirstname()  # Japanese first name
name.JPLastname()   # Japanese last name
```

### India
```python
name.INFirstname()  # Hindi first name
name.INLastname()   # Hindi last name
```

### Saudi Arabia
```python
name.SAFirstname()  # Arabic first name
name.SALastname()   # Arabic last name
```

### Turkey
```python
name.TRFirstname()  # Turkish first name
name.TRLastname()   # Turkish last name
```

## Test Data Generation

```python
import name

# Generate 100 diverse test users
users = []
for i in range(100):
    firstname, lastname, country = name.random()
    users.append({
        'id': i + 1,
        'name': f"{firstname} {lastname}",
        'country': country
    })

# Use in your tests
for user in users[:5]:  # Show first 5
    print(f"User {user['id']}: {user['name']} ({user['country']})")
```

## Features

- ✅ 49 Asian countries
- ✅ 9,800 authentic names
- ✅ Native scripts (Bangla, Chinese, Arabic, Japanese, Korean, etc.)
- ✅ Random selection
- ✅ Zero dependencies
- ✅ Fast and cached

## Need Help?

See `README.md` for full documentation or `test_example.py` for working examples.

