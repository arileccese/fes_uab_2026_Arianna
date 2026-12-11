"""Conversions d'unitats reutilitzables del sistema de sensors."""


def celsius_a_kelvin(temperatura):
    """Converteix una temperatura en graus Celsius a kelvins."""
    return temperatura + 273.15


def milivolts_a_volts(tensio):
    """Converteix una tensió en mil·livolts a volts."""
    return tensio / 1000


# Aquesta demostració s'executa en llançar el fitxer directament.
# Quan un altre fitxer importa conversions, només es defineixen les funcions.
if __name__ == "__main__":
    print(celsius_a_kelvin(25))  # 298.15
    print(milivolts_a_volts(3300))  # 3.3


#Si importas conversions.py desde otro archivo o notebook: Puedes usar todas sus funciones (celsius_a_kelvin, milivolts_a_volts, etc.), pero el bloque if __name__ == "__main__": no se ejecuta porque __name__ vale "conversions", no "__main__".

#Si ejecutas conversions.py directamente: Ahí __name__ sí vale "__main__", así que se ejecutan las pruebas o ejemplos que pusiste dentro de ese bloque.