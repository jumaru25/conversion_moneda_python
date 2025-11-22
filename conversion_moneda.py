#  Paso 1: Definir el valor actual del Euro y Dólar con respecto al Peso Mexicano

tipo_cambio_eur_a_mxn = 23.70 #  En un caso mas realista habria que consumir información actualizada de una BDD o API
tipo_cambio_usd_a_mxn = 20.75 #  En un caso mas realista habria que consumir información actualizada de una BDD o API

#  Paso 2: Solicitar al usuario el tipo de conversión (Euro a Mex o Dólar a Mex)

tipo_conversion = input("Ingrese la moneda origen para la conversión (EUR/USD): ")

#  Paso 3: Solicitar al usaurio el monto a covertir

moneda_a_convertir = float(input("Ingrese el monto a convertir: "))

#  Paso 4: Realizar la conversión utilizando el tipo de cambio correspondiente
#  Paso 5: Mostar el resultado de la conversión al usuario

if tipo_conversion.upper() == "EUR":
    resultado = moneda_a_convertir * tipo_cambio_eur_a_mxn
    print("El resultado de la conversión de EUR a MXN es:", resultado)
elif tipo_conversion.upper() == "USD":
    resultado = moneda_a_convertir * tipo_cambio_usd_a_mxn
    print("El resultado de la conversión de USD a MXN es:", resultado)
else:
    print("No está disponible este tipo de conversión actualmente")