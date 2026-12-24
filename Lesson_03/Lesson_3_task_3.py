from address import Address
from mailing import Mailing

to_address = Address("123456", "Тверь", "Ленина", "15", "30")
from_address = Address("123321", "Москва", "Московская", "10", "74")

mailing = Mailing(to_address, from_address, 300, "TRACK123456789")

print(
    f"Отправление {mailing.track} из "
    f"{mailing.from_address.index}, {mailing.from_address.city}, "
    f"{mailing.from_address.street}, {mailing.from_address.house} - {mailing.from_address.apartment} в "
    f"{mailing.to_address.index}, {mailing.to_address.city}, "
    f"{mailing.to_address.street}, {mailing.to_address.house} - {mailing.to_address.apartment}. "
    f"Стоимость {mailing.cost} рублей."
)
