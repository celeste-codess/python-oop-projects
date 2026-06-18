from areas import Areas

entrada = input("Ingresa tu numero (separados por espacio, en caso de ser dos): ")
datos_limpios = entrada.split()
calcular = Areas(datos_limpios)
calcular.contar()
