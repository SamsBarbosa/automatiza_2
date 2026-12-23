import platform


def get_system_info():
    system_info = {
        "system": platform.system(),
        "node": platform.node(),
        "release": platform.release(),
        "version": platform.version(),
        "machine": platform.machine(),
        "processor": platform.processor()
    }
    return system_info

info = get_system_info()

for chave, valor in info.items():
    print(f"{chave}: {valor}")


def check_version_python (current_version):

  versao_minima = ((3, 10))

  if current_version < versao_minima:
    return False 
  else:
    return True
  

versao_instalada= tuple(map(int, platform.python_version().split('.')))
resultado = check_version_python((versao_instalada))
print (resultado)

if resultado :
   print("Versão do Python é compatível.")
else:
   print("Versão do Python não é compatível.")
