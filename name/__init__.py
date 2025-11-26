"""
Name Module - Generate authentic names from 49 Asian countries
"""

import json
import random as _random
import os
from pathlib import Path

# Get the directory containing this file
_MODULE_DIR = Path(__file__).parent
_DATA_DIR = _MODULE_DIR / "data"

# Cache for loaded data
_data_cache = {}

def _load_country_data(country_code):
    """Load and cache country data from JSON file"""
    if country_code not in _data_cache:
        file_path = _DATA_DIR / f"{country_code}.json"
        if not file_path.exists():
            raise ValueError(f"Country code '{country_code}' not found")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            _data_cache[country_code] = json.load(f)
    
    return _data_cache[country_code]

def _get_random_name(country_code, name_type):
    """Get a random name from the specified country"""
    data = _load_country_data(country_code)
    return _random.choice(data[name_type])

# List of all available countries
_ALL_COUNTRIES = [
    'china', 'japan', 'southkorea', 'northkorea', 'mongolia', 'taiwan',
    'brunei', 'cambodia', 'easttimor', 'indonesia', 'laos', 'malaysia', 
    'myanmar', 'philippines', 'singapore', 'thailand', 'vietnam',
    'afghanistan', 'bangladesh', 'bhutan', 'india', 'maldives', 'nepal', 
    'pakistan', 'srilanka',
    'iran', 'kazakhstan', 'kyrgyzstan', 'tajikistan', 'turkmenistan', 'uzbekistan',
    'armenia', 'azerbaijan', 'bahrain', 'cyprus', 'georgia', 'iraq', 'israel',
    'jordan', 'kuwait', 'lebanon', 'oman', 'palestine', 'qatar', 'saudiarabia',
    'syria', 'turkey', 'uae', 'yemen'
]

def random():
    """
    Get a random name from a randomly selected country.
    Returns a tuple of (firstname, lastname, country_code).
    
    Example:
        firstname, lastname, country = name.random()
        print(f"{firstname} {lastname} from {country}")
    """
    country_code = _random.choice(_ALL_COUNTRIES)
    firstname = _get_random_name(country_code, 'first_names')
    lastname = _get_random_name(country_code, 'last_names')
    return (firstname, lastname, country_code)

# East Asia
def CNFirstname():
    """Get a random Chinese first name"""
    return _get_random_name('china', 'first_names')

def CNLastname():
    """Get a random Chinese last name"""
    return _get_random_name('china', 'last_names')

def JPFirstname():
    """Get a random Japanese first name"""
    return _get_random_name('japan', 'first_names')

def JPLastname():
    """Get a random Japanese last name"""
    return _get_random_name('japan', 'last_names')

def KRFirstname():
    """Get a random South Korean first name"""
    return _get_random_name('southkorea', 'first_names')

def KRLastname():
    """Get a random South Korean last name"""
    return _get_random_name('southkorea', 'last_names')

def KPFirstname():
    """Get a random North Korean first name"""
    return _get_random_name('northkorea', 'first_names')

def KPLastname():
    """Get a random North Korean last name"""
    return _get_random_name('northkorea', 'last_names')

def MNFirstname():
    """Get a random Mongolian first name"""
    return _get_random_name('mongolia', 'first_names')

def MNLastname():
    """Get a random Mongolian last name"""
    return _get_random_name('mongolia', 'last_names')

def TWFirstname():
    """Get a random Taiwanese first name"""
    return _get_random_name('taiwan', 'first_names')

def TWLastname():
    """Get a random Taiwanese last name"""
    return _get_random_name('taiwan', 'last_names')

# Southeast Asia
def BNFirstname():
    """Get a random Bruneian first name"""
    return _get_random_name('brunei', 'first_names')

def BNLastname():
    """Get a random Bruneian last name"""
    return _get_random_name('brunei', 'last_names')

def KHFirstname():
    """Get a random Cambodian first name"""
    return _get_random_name('cambodia', 'first_names')

def KHLastname():
    """Get a random Cambodian last name"""
    return _get_random_name('cambodia', 'last_names')

def TLFirstname():
    """Get a random East Timorese first name"""
    return _get_random_name('easttimor', 'first_names')

def TLLastname():
    """Get a random East Timorese last name"""
    return _get_random_name('easttimor', 'last_names')

def IDFirstname():
    """Get a random Indonesian first name"""
    return _get_random_name('indonesia', 'first_names')

def IDLastname():
    """Get a random Indonesian last name"""
    return _get_random_name('indonesia', 'last_names')

def LAFirstname():
    """Get a random Laotian first name"""
    return _get_random_name('laos', 'first_names')

def LALastname():
    """Get a random Laotian last name"""
    return _get_random_name('laos', 'last_names')

def MYFirstname():
    """Get a random Malaysian first name"""
    return _get_random_name('malaysia', 'first_names')

def MYLastname():
    """Get a random Malaysian last name"""
    return _get_random_name('malaysia', 'last_names')

def MMFirstname():
    """Get a random Myanmar first name"""
    return _get_random_name('myanmar', 'first_names')

def MMLastname():
    """Get a random Myanmar last name"""
    return _get_random_name('myanmar', 'last_names')

def PHFirstname():
    """Get a random Filipino first name"""
    return _get_random_name('philippines', 'first_names')

def PHLastname():
    """Get a random Filipino last name"""
    return _get_random_name('philippines', 'last_names')

def SGFirstname():
    """Get a random Singaporean first name"""
    return _get_random_name('singapore', 'first_names')

def SGLastname():
    """Get a random Singaporean last name"""
    return _get_random_name('singapore', 'last_names')

def THFirstname():
    """Get a random Thai first name"""
    return _get_random_name('thailand', 'first_names')

def THLastname():
    """Get a random Thai last name"""
    return _get_random_name('thailand', 'last_names')

def VNFirstname():
    """Get a random Vietnamese first name"""
    return _get_random_name('vietnam', 'first_names')

def VNLastname():
    """Get a random Vietnamese last name"""
    return _get_random_name('vietnam', 'last_names')

# South Asia
def AFFirstname():
    """Get a random Afghan first name"""
    return _get_random_name('afghanistan', 'first_names')

def AFLastname():
    """Get a random Afghan last name"""
    return _get_random_name('afghanistan', 'last_names')

def BDFirstname():
    """Get a random Bangladeshi first name"""
    return _get_random_name('bangladesh', 'first_names')

def BDLastname():
    """Get a random Bangladeshi last name"""
    return _get_random_name('bangladesh', 'last_names')

def BTFirstname():
    """Get a random Bhutanese first name"""
    return _get_random_name('bhutan', 'first_names')

def BTLastname():
    """Get a random Bhutanese last name"""
    return _get_random_name('bhutan', 'last_names')

def INFirstname():
    """Get a random Indian first name"""
    return _get_random_name('india', 'first_names')

def INLastname():
    """Get a random Indian last name"""
    return _get_random_name('india', 'last_names')

def MVFirstname():
    """Get a random Maldivian first name"""
    return _get_random_name('maldives', 'first_names')

def MVLastname():
    """Get a random Maldivian last name"""
    return _get_random_name('maldives', 'last_names')

def NPFirstname():
    """Get a random Nepali first name"""
    return _get_random_name('nepal', 'first_names')

def NPLastname():
    """Get a random Nepali last name"""
    return _get_random_name('nepal', 'last_names')

def PKFirstname():
    """Get a random Pakistani first name"""
    return _get_random_name('pakistan', 'first_names')

def PKLastname():
    """Get a random Pakistani last name"""
    return _get_random_name('pakistan', 'last_names')

def LKFirstname():
    """Get a random Sri Lankan first name"""
    return _get_random_name('srilanka', 'first_names')

def LKLastname():
    """Get a random Sri Lankan last name"""
    return _get_random_name('srilanka', 'last_names')

# Central Asia
def IRFirstname():
    """Get a random Iranian first name"""
    return _get_random_name('iran', 'first_names')

def IRLastname():
    """Get a random Iranian last name"""
    return _get_random_name('iran', 'last_names')

def KZFirstname():
    """Get a random Kazakh first name"""
    return _get_random_name('kazakhstan', 'first_names')

def KZLastname():
    """Get a random Kazakh last name"""
    return _get_random_name('kazakhstan', 'last_names')

def KGFirstname():
    """Get a random Kyrgyz first name"""
    return _get_random_name('kyrgyzstan', 'first_names')

def KGLastname():
    """Get a random Kyrgyz last name"""
    return _get_random_name('kyrgyzstan', 'last_names')

def TJFirstname():
    """Get a random Tajik first name"""
    return _get_random_name('tajikistan', 'first_names')

def TJLastname():
    """Get a random Tajik last name"""
    return _get_random_name('tajikistan', 'last_names')

def TMFirstname():
    """Get a random Turkmen first name"""
    return _get_random_name('turkmenistan', 'first_names')

def TMLastname():
    """Get a random Turkmen last name"""
    return _get_random_name('turkmenistan', 'last_names')

def UZFirstname():
    """Get a random Uzbek first name"""
    return _get_random_name('uzbekistan', 'first_names')

def UZLastname():
    """Get a random Uzbek last name"""
    return _get_random_name('uzbekistan', 'last_names')

# West Asia
def AMFirstname():
    """Get a random Armenian first name"""
    return _get_random_name('armenia', 'first_names')

def AMLastname():
    """Get a random Armenian last name"""
    return _get_random_name('armenia', 'last_names')

def AZFirstname():
    """Get a random Azerbaijani first name"""
    return _get_random_name('azerbaijan', 'first_names')

def AZLastname():
    """Get a random Azerbaijani last name"""
    return _get_random_name('azerbaijan', 'last_names')

def BHFirstname():
    """Get a random Bahraini first name"""
    return _get_random_name('bahrain', 'first_names')

def BHLastname():
    """Get a random Bahraini last name"""
    return _get_random_name('bahrain', 'last_names')

def CYFirstname():
    """Get a random Cypriot first name"""
    return _get_random_name('cyprus', 'first_names')

def CYLastname():
    """Get a random Cypriot last name"""
    return _get_random_name('cyprus', 'last_names')

def GEFirstname():
    """Get a random Georgian first name"""
    return _get_random_name('georgia', 'first_names')

def GELastname():
    """Get a random Georgian last name"""
    return _get_random_name('georgia', 'last_names')

def IQFirstname():
    """Get a random Iraqi first name"""
    return _get_random_name('iraq', 'first_names')

def IQLastname():
    """Get a random Iraqi last name"""
    return _get_random_name('iraq', 'last_names')

def ILFirstname():
    """Get a random Israeli first name"""
    return _get_random_name('israel', 'first_names')

def ILLastname():
    """Get a random Israeli last name"""
    return _get_random_name('israel', 'last_names')

def JOFirstname():
    """Get a random Jordanian first name"""
    return _get_random_name('jordan', 'first_names')

def JOLastname():
    """Get a random Jordanian last name"""
    return _get_random_name('jordan', 'last_names')

def KWFirstname():
    """Get a random Kuwaiti first name"""
    return _get_random_name('kuwait', 'first_names')

def KWLastname():
    """Get a random Kuwaiti last name"""
    return _get_random_name('kuwait', 'last_names')

def LBFirstname():
    """Get a random Lebanese first name"""
    return _get_random_name('lebanon', 'first_names')

def LBLastname():
    """Get a random Lebanese last name"""
    return _get_random_name('lebanon', 'last_names')

def OMFirstname():
    """Get a random Omani first name"""
    return _get_random_name('oman', 'first_names')

def OMLastname():
    """Get a random Omani last name"""
    return _get_random_name('oman', 'last_names')

def PSFirstname():
    """Get a random Palestinian first name"""
    return _get_random_name('palestine', 'first_names')

def PSLastname():
    """Get a random Palestinian last name"""
    return _get_random_name('palestine', 'last_names')

def QAFirstname():
    """Get a random Qatari first name"""
    return _get_random_name('qatar', 'first_names')

def QALastname():
    """Get a random Qatari last name"""
    return _get_random_name('qatar', 'last_names')

def SAFirstname():
    """Get a random Saudi Arabian first name"""
    return _get_random_name('saudiarabia', 'first_names')

def SALastname():
    """Get a random Saudi Arabian last name"""
    return _get_random_name('saudiarabia', 'last_names')

def SYFirstname():
    """Get a random Syrian first name"""
    return _get_random_name('syria', 'first_names')

def SYLastname():
    """Get a random Syrian last name"""
    return _get_random_name('syria', 'last_names')

def TRFirstname():
    """Get a random Turkish first name"""
    return _get_random_name('turkey', 'first_names')

def TRLastname():
    """Get a random Turkish last name"""
    return _get_random_name('turkey', 'last_names')

def AEFirstname():
    """Get a random Emirati first name"""
    return _get_random_name('uae', 'first_names')

def AELastname():
    """Get a random Emirati last name"""
    return _get_random_name('uae', 'last_names')

def YEFirstname():
    """Get a random Yemeni first name"""
    return _get_random_name('yemen', 'first_names')

def YELastname():
    """Get a random Yemeni last name"""
    return _get_random_name('yemen', 'last_names')

# Export all functions
__all__ = [
    # Random function
    'random',
    
    # East Asia
    'CNFirstname', 'CNLastname',
    'JPFirstname', 'JPLastname',
    'KRFirstname', 'KRLastname',
    'KPFirstname', 'KPLastname',
    'MNFirstname', 'MNLastname',
    'TWFirstname', 'TWLastname',
    
    # Southeast Asia
    'BNFirstname', 'BNLastname',
    'KHFirstname', 'KHLastname',
    'TLFirstname', 'TLLastname',
    'IDFirstname', 'IDLastname',
    'LAFirstname', 'LALastname',
    'MYFirstname', 'MYLastname',
    'MMFirstname', 'MMLastname',
    'PHFirstname', 'PHLastname',
    'SGFirstname', 'SGLastname',
    'THFirstname', 'THLastname',
    'VNFirstname', 'VNLastname',
    
    # South Asia
    'AFFirstname', 'AFLastname',
    'BDFirstname', 'BDLastname',
    'BTFirstname', 'BTLastname',
    'INFirstname', 'INLastname',
    'MVFirstname', 'MVLastname',
    'NPFirstname', 'NPLastname',
    'PKFirstname', 'PKLastname',
    'LKFirstname', 'LKLastname',
    
    # Central Asia
    'IRFirstname', 'IRLastname',
    'KZFirstname', 'KZLastname',
    'KGFirstname', 'KGLastname',
    'TJFirstname', 'TJLastname',
    'TMFirstname', 'TMLastname',
    'UZFirstname', 'UZLastname',
    
    # West Asia
    'AMFirstname', 'AMLastname',
    'AZFirstname', 'AZLastname',
    'BHFirstname', 'BHLastname',
    'CYFirstname', 'CYLastname',
    'GEFirstname', 'GELastname',
    'IQFirstname', 'IQLastname',
    'ILFirstname', 'ILLastname',
    'JOFirstname', 'JOLastname',
    'KWFirstname', 'KWLastname',
    'LBFirstname', 'LBLastname',
    'OMFirstname', 'OMLastname',
    'PSFirstname', 'PSLastname',
    'QAFirstname', 'QALastname',
    'SAFirstname', 'SALastname',
    'SYFirstname', 'SYLastname',
    'TRFirstname', 'TRLastname',
    'AEFirstname', 'AELastname',
    'YEFirstname', 'YELastname',
]

