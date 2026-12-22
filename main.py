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
print(get_system_info())


def check_version_python ():

  versao_minima = (3, 10)
  current_version = tuple(map(int, platform.python_version().split('.')))

  if current_version < versao_minima:
    return False 
  else:
    return True

resultado = check_version_python()
print (resultado)

if resultado :
   print("Versão do Python é compatível.")
else:
   print("Versão do Python não é compatível.")
