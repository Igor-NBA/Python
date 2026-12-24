from smartphone import Smartphone

catalog = [
    Smartphone("Apple", "iPhone 16", "+79181234567"),
    Smartphone("Samsung", "Galaxy", "+79162345678"),
    Smartphone("Xiaomi", "Honor", "+79373456789"),
    Smartphone("Huawei", "P50 Pro", "+79484567890"),
    Smartphone("Google", "Samsung", "+79595678901"),
]

for phone in catalog:
    print(f"{phone.brand} - {phone.model}. {phone.phone_number}")
