# Installation and Quick Start Guide

## Installation

The module is ready to use! Simply ensure the `name` directory is in your project.

## Directory Structure

```
NAME MODULE/
├── name/
│   ├── __init__.py          # Main module with all functions
│   └── data/                # JSON data files
│       ├── china.json
│       ├── japan.json
│       ├── bangladesh.json
│       └── ... (49 files total)
├── README.md                # Full documentation
├── test_example.py          # Example usage
└── INSTALLATION.md          # This file
```

## Quick Start

### 1. Basic Usage (as requested)

```python
import name

# Bangladesh names (your example)
print(name.BDFirstname())    # e.g., "আবদুল"
print(name.BDLastname())     # e.g., "আহমেদ"

# Full name
full_name = f"{name.BDFirstname()} {name.BDLastname()}"
print(full_name)  # e.g., "রহমান আহমেদ"
```

### 2. Run the Test

```bash
python test_example.py
```

This will display sample names from multiple countries.

### 3. Use in Your Project

```python
import name

# Generate test data
for i in range(10):
    firstname = name.BDFirstname()
    lastname = name.BDLastname()
    print(f"User {i+1}: {firstname} {lastname}")
```

### 4. Random Name Generator (NEW!)

Get random names from randomly selected countries:

```python
import name

# Get a random name from any of the 49 countries
firstname, lastname, country = name.random()
print(f"{firstname} {lastname} from {country}")

# Generate multiple random names
for i in range(10):
    firstname, lastname, country = name.random()
    print(f"{i+1}. {firstname} {lastname} ({country})")
```

## All Available Functions

### Random Name Generator

- `random()` - Returns a tuple of (firstname, lastname, country_code) from a randomly selected country

### Country-Specific Functions

Format: `{CountryCode}Firstname()` and `{CountryCode}Lastname()`

**East Asia:**
- `CNFirstname()`, `CNLastname()` - China (中文)
- `JPFirstname()`, `JPLastname()` - Japan (日本語)
- `KRFirstname()`, `KRLastname()` - South Korea (한국어)
- `KPFirstname()`, `KPLastname()` - North Korea (조선말)
- `MNFirstname()`, `MNLastname()` - Mongolia (Монгол)
- `TWFirstname()`, `TWLastname()` - Taiwan (中文)

**Southeast Asia:**
- `BNFirstname()`, `BNLastname()` - Brunei
- `KHFirstname()`, `KHLastname()` - Cambodia (ភាសាខ្មែរ)
- `TLFirstname()`, `TLLastname()` - East Timor (Português)
- `IDFirstname()`, `IDLastname()` - Indonesia
- `LAFirstname()`, `LALastname()` - Laos (ພາສາລາວ)
- `MYFirstname()`, `MYLastname()` - Malaysia
- `MMFirstname()`, `MMLastname()` - Myanmar (မြန်မာ)
- `PHFirstname()`, `PHLastname()` - Philippines
- `SGFirstname()`, `SGLastname()` - Singapore
- `THFirstname()`, `THLastname()` - Thailand (ไทย)
- `VNFirstname()`, `VNLastname()` - Vietnam (Tiếng Việt)

**South Asia:**
- `AFFirstname()`, `AFLastname()` - Afghanistan (دری/پښتو)
- `BDFirstname()`, `BDLastname()` - Bangladesh (বাংলা)
- `BTFirstname()`, `BTLastname()` - Bhutan (རྫོང་ཁ)
- `INFirstname()`, `INLastname()` - India (हिन्दी)
- `MVFirstname()`, `MVLastname()` - Maldives (ދިވެހި)
- `NPFirstname()`, `NPLastname()` - Nepal (नेपाली)
- `PKFirstname()`, `PKLastname()` - Pakistan (اردو)
- `LKFirstname()`, `LKLastname()` - Sri Lanka (සිංහල)

**Central Asia:**
- `IRFirstname()`, `IRLastname()` - Iran (فارسی)
- `KZFirstname()`, `KZLastname()` - Kazakhstan (Қазақша)
- `KGFirstname()`, `KGLastname()` - Kyrgyzstan (Кыргызча)
- `TJFirstname()`, `TJLastname()` - Tajikistan (Тоҷикӣ)
- `TMFirstname()`, `TMLastname()` - Turkmenistan (Türkmençe)
- `UZFirstname()`, `UZLastname()` - Uzbekistan (Ўзбекча)

**West Asia:**
- `AMFirstname()`, `AMLastname()` - Armenia (Հայերեն)
- `AZFirstname()`, `AZLastname()` - Azerbaijan (Azərbaycan)
- `BHFirstname()`, `BHLastname()` - Bahrain (العربية)
- `CYFirstname()`, `CYLastname()` - Cyprus (Ελληνικά)
- `GEFirstname()`, `GELastname()` - Georgia (ქართული)
- `IQFirstname()`, `IQLastname()` - Iraq (العربية)
- `ILFirstname()`, `ILLastname()` - Israel (עברית)
- `JOFirstname()`, `JOLastname()` - Jordan (العربية)
- `KWFirstname()`, `KWLastname()` - Kuwait (العربية)
- `LBFirstname()`, `LBLastname()` - Lebanon (العربية)
- `OMFirstname()`, `OMLastname()` - Oman (العربية)
- `PSFirstname()`, `PSLastname()` - Palestine (العربية)
- `QAFirstname()`, `QALastname()` - Qatar (العربية)
- `SAFirstname()`, `SALastname()` - Saudi Arabia (العربية)
- `SYFirstname()`, `SYLastname()` - Syria (العربية)
- `TRFirstname()`, `TRLastname()` - Turkey (Türkçe)
- `AEFirstname()`, `AELastname()` - UAE (العربية)
- `YEFirstname()`, `YELastname()` - Yemen (العربية)

## Requirements

- Python 3.6 or higher
- No external dependencies required

## Features

✅ 49 countries covered  
✅ 100 first names per country  
✅ 100 last names per country  
✅ Native scripts (Bengali, Chinese, Arabic, Japanese, Korean, Thai, etc.)  
✅ Random selection  
✅ **NEW: `random()` function** - Get random names from random countries!  
✅ Simple API  
✅ Fast performance with caching  

## Support

If you encounter any issues:
1. Ensure you're using Python 3.6+
2. Make sure the `name/data/` directory contains all JSON files
3. For Windows console output, UTF-8 encoding is required (see test_example.py)

## License

Open source - feel free to use in any project!

