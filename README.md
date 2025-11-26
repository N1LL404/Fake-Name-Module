# Asian Names Module

A comprehensive Python module for generating authentic names from 49 Asian countries in their native scripts. Each country includes 100 first names and 100 last names in the appropriate native language and script.

## Features

- **49 Asian countries** covered with authentic names
- **Native scripts** - names in Bengali, Chinese, Arabic, Japanese, Korean, Thai, Hebrew, Armenian, Georgian, and more
- **9,800 total names** (100 first names + 100 last names per country)
- **Simple API** - Easy to use function naming convention
- **No external dependencies** - Pure Python with JSON data files

## Installation

Simply copy the `name` directory to your project or add it to your Python path.

```bash
# Clone or download this repository
# Then import in your Python code
```

## Usage

The module uses a simple naming convention: `{CountryCode}Firstname()` and `{CountryCode}Lastname()`

### Basic Example

```python
import name

# Bangladesh
print(name.BDFirstname())  # e.g., "আবদুল"
print(name.BDLastname())   # e.g., "আহমেদ"

# Japan
print(name.JPFirstname())  # e.g., "太郎"
print(name.JPLastname())   # e.g., "佐藤"

# Saudi Arabia
print(name.SAFirstname())  # e.g., "محمد"
print(name.SALastname())   # e.g., "آل سعود"
```

### Random Name Generator (NEW!)

Get a random name from a randomly selected country:

```python
import name

# Get a random name from any of the 49 countries
firstname, lastname, country = name.random()
print(f"{firstname} {lastname} from {country}")
# Example output: "นิพนธ์ คง from thailand"

# Generate multiple random names
for i in range(5):
    firstname, lastname, country = name.random()
    print(f"{firstname} {lastname}")
```

### Generate Full Names

```python
import name

# Generate a full Bangladeshi name
full_name = f"{name.BDFirstname()} {name.BDLastname()}"
print(full_name)

# Generate multiple names
for i in range(5):
    print(f"{name.CNFirstname()} {name.CNLastname()}")  # Chinese names
```

## Supported Countries

### East Asia (6 countries)
- 🇨🇳 China: `CNFirstname()`, `CNLastname()`
- 🇯🇵 Japan: `JPFirstname()`, `JPLastname()`
- 🇰🇷 South Korea: `KRFirstname()`, `KRLastname()`
- 🇰🇵 North Korea: `KPFirstname()`, `KPLastname()`
- 🇲🇳 Mongolia: `MNFirstname()`, `MNLastname()`
- 🇹🇼 Taiwan: `TWFirstname()`, `TWLastname()`

### Southeast Asia (11 countries)
- 🇧🇳 Brunei: `BNFirstname()`, `BNLastname()`
- 🇰🇭 Cambodia: `KHFirstname()`, `KHLastname()`
- 🇹🇱 East Timor: `TLFirstname()`, `TLLastname()`
- 🇮🇩 Indonesia: `IDFirstname()`, `IDLastname()`
- 🇱🇦 Laos: `LAFirstname()`, `LALastname()`
- 🇲🇾 Malaysia: `MYFirstname()`, `MYLastname()`
- 🇲🇲 Myanmar: `MMFirstname()`, `MMLastname()`
- 🇵🇭 Philippines: `PHFirstname()`, `PHLastname()`
- 🇸🇬 Singapore: `SGFirstname()`, `SGLastname()`
- 🇹🇭 Thailand: `THFirstname()`, `THLastname()`
- 🇻🇳 Vietnam: `VNFirstname()`, `VNLastname()`

### South Asia (8 countries)
- 🇦🇫 Afghanistan: `AFFirstname()`, `AFLastname()`
- 🇧🇩 Bangladesh: `BDFirstname()`, `BDLastname()`
- 🇧🇹 Bhutan: `BTFirstname()`, `BTLastname()`
- 🇮🇳 India: `INFirstname()`, `INLastname()`
- 🇲🇻 Maldives: `MVFirstname()`, `MVLastname()`
- 🇳🇵 Nepal: `NPFirstname()`, `NPLastname()`
- 🇵🇰 Pakistan: `PKFirstname()`, `PKLastname()`
- 🇱🇰 Sri Lanka: `LKFirstname()`, `LKLastname()`

### Central Asia (6 countries)
- 🇮🇷 Iran: `IRFirstname()`, `IRLastname()`
- 🇰🇿 Kazakhstan: `KZFirstname()`, `KZLastname()`
- 🇰🇬 Kyrgyzstan: `KGFirstname()`, `KGLastname()`
- 🇹🇯 Tajikistan: `TJFirstname()`, `TJLastname()`
- 🇹🇲 Turkmenistan: `TMFirstname()`, `TMLastname()`
- 🇺🇿 Uzbekistan: `UZFirstname()`, `UZLastname()`

### West Asia (19 countries)
- 🇦🇲 Armenia: `AMFirstname()`, `AMLastname()`
- 🇦🇿 Azerbaijan: `AZFirstname()`, `AZLastname()`
- 🇧🇭 Bahrain: `BHFirstname()`, `BHLastname()`
- 🇨🇾 Cyprus: `CYFirstname()`, `CYLastname()`
- 🇬🇪 Georgia: `GEFirstname()`, `GELastname()`
- 🇮🇶 Iraq: `IQFirstname()`, `IQLastname()`
- 🇮🇱 Israel: `ILFirstname()`, `ILLastname()`
- 🇯🇴 Jordan: `JOFirstname()`, `JOLastname()`
- 🇰🇼 Kuwait: `KWFirstname()`, `KWLastname()`
- 🇱🇧 Lebanon: `LBFirstname()`, `LBLastname()`
- 🇴🇲 Oman: `OMFirstname()`, `OMLastname()`
- 🇵🇸 Palestine: `PSFirstname()`, `PSLastname()`
- 🇶🇦 Qatar: `QAFirstname()`, `QALastname()`
- 🇸🇦 Saudi Arabia: `SAFirstname()`, `SALastname()`
- 🇸🇾 Syria: `SYFirstname()`, `SYLastname()`
- 🇹🇷 Turkey: `TRFirstname()`, `TRLastname()`
- 🇦🇪 UAE: `AEFirstname()`, `AELastname()`
- 🇾🇪 Yemen: `YEFirstname()`, `YELastname()`

## Country Code Reference

The module uses ISO 3166-1 alpha-2 country codes:

| Country | Code | Functions |
|---------|------|-----------|
| Afghanistan | AF | `AFFirstname()`, `AFLastname()` |
| Armenia | AM | `AMFirstname()`, `AMLastname()` |
| Azerbaijan | AZ | `AZFirstname()`, `AZLastname()` |
| Bahrain | BH | `BHFirstname()`, `BHLastname()` |
| Bangladesh | BD | `BDFirstname()`, `BDLastname()` |
| Bhutan | BT | `BTFirstname()`, `BTLastname()` |
| Brunei | BN | `BNFirstname()`, `BNLastname()` |
| Cambodia | KH | `KHFirstname()`, `KHLastname()` |
| China | CN | `CNFirstname()`, `CNLastname()` |
| Cyprus | CY | `CYFirstname()`, `CYLastname()` |
| East Timor | TL | `TLFirstname()`, `TLLastname()` |
| Georgia | GE | `GEFirstname()`, `GELastname()` |
| India | IN | `INFirstname()`, `INLastname()` |
| Indonesia | ID | `IDFirstname()`, `IDLastname()` |
| Iran | IR | `IRFirstname()`, `IRLastname()` |
| Iraq | IQ | `IQFirstname()`, `IQLastname()` |
| Israel | IL | `ILFirstname()`, `ILLastname()` |
| Japan | JP | `JPFirstname()`, `JPLastname()` |
| Jordan | JO | `JOFirstname()`, `JOLastname()` |
| Kazakhstan | KZ | `KZFirstname()`, `KZLastname()` |
| Kuwait | KW | `KWFirstname()`, `KWLastname()` |
| Kyrgyzstan | KG | `KGFirstname()`, `KGLastname()` |
| Laos | LA | `LAFirstname()`, `LALastname()` |
| Lebanon | LB | `LBFirstname()`, `LBLastname()` |
| Malaysia | MY | `MYFirstname()`, `MYLastname()` |
| Maldives | MV | `MVFirstname()`, `MVLastname()` |
| Mongolia | MN | `MNFirstname()`, `MNLastname()` |
| Myanmar | MM | `MMFirstname()`, `MMLastname()` |
| Nepal | NP | `NPFirstname()`, `NPLastname()` |
| North Korea | KP | `KPFirstname()`, `KPLastname()` |
| Oman | OM | `OMFirstname()`, `OMLastname()` |
| Pakistan | PK | `PKFirstname()`, `PKLastname()` |
| Palestine | PS | `PSFirstname()`, `PSLastname()` |
| Philippines | PH | `PHFirstname()`, `PHLastname()` |
| Qatar | QA | `QAFirstname()`, `QALastname()` |
| Saudi Arabia | SA | `SAFirstname()`, `SALastname()` |
| Singapore | SG | `SGFirstname()`, `SGLastname()` |
| South Korea | KR | `KRFirstname()`, `KRLastname()` |
| Sri Lanka | LK | `LKFirstname()`, `LKLastname()` |
| Syria | SY | `SYFirstname()`, `SYLastname()` |
| Taiwan | TW | `TWFirstname()`, `TWLastname()` |
| Tajikistan | TJ | `TJFirstname()`, `TJLastname()` |
| Thailand | TH | `THFirstname()`, `THLastname()` |
| Turkey | TR | `TRFirstname()`, `TRLastname()` |
| Turkmenistan | TM | `TMFirstname()`, `TMLastname()` |
| UAE | AE | `AEFirstname()`, `AELastname()` |
| Uzbekistan | UZ | `UZFirstname()`, `UZLastname()` |
| Vietnam | VN | `VNFirstname()`, `VNLastname()` |
| Yemen | YE | `YEFirstname()`, `YELastname()` |

## Data Format

Each country has its own JSON file in the `name/data/` directory containing:

```json
{
  "first_names": ["name1", "name2", "name3", ...],
  "last_names": ["surname1", "surname2", "surname3", ...]
}
```

## Technical Details

- **Random Selection**: Each function call returns a randomly selected name from the country's pool
- **Caching**: Data files are loaded once and cached for performance
- **Unicode Support**: Full UTF-8 support for all scripts
- **Python 3.6+**: Compatible with Python 3.6 and above

## Examples

### Generate Random Names from Any Country

```python
import name

# Generate 10 random names from random countries
for i in range(10):
    firstname, lastname, country = name.random()
    print(f"{i+1}. {firstname} {lastname} (from {country})")
```

### Generate Test Data

```python
import name

# Generate test users from different countries
users = []
for _ in range(10):
    user = {
        'name': f"{name.INFirstname()} {name.INLastname()}",
        'country': 'India'
    }
    users.append(user)

for user in users:
    print(f"{user['name']} from {user['country']}")
```

### Generate Diverse Random Dataset

```python
import name

# Create a diverse dataset with random names from all 49 countries
dataset = []
for i in range(100):
    firstname, lastname, country = name.random()
    dataset.append({
        'id': i + 1,
        'firstname': firstname,
        'lastname': lastname,
        'country': country
    })

# Now you have 100 names from various Asian countries
```

### Mix of Countries

```python
import name

countries = [
    ('BD', 'Bangladesh'),
    ('CN', 'China'),
    ('JP', 'Japan'),
    ('TR', 'Turkey'),
    ('SA', 'Saudi Arabia')
]

for code, country_name in countries:
    firstname = getattr(name, f"{code}Firstname")()
    lastname = getattr(name, f"{code}Lastname")()
    print(f"{country_name}: {firstname} {lastname}")
```

## License

This project is open source and available for use in any project.

## Contributing

Contributions are welcome! Feel free to:
- Add more names to existing countries
- Suggest improvements to name authenticity
- Report any issues

## Notes

- Names are culturally authentic and in native scripts where applicable
- Each country has 100 unique first names and 100 unique last names
- Names are randomly selected on each function call
- Perfect for testing, mock data, and development purposes

## Author

Created with cultural authenticity and respect for naming conventions across Asia.

