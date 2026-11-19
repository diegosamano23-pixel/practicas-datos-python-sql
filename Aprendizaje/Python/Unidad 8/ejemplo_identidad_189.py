from hashlib import sha256
from uuid import uuid4


datos = b"total=12"
huella = sha256(datos).hexdigest()

print(len(huella))
print(huella == sha256(b"total=12").hexdigest())
print(huella == sha256(b"total=13").hexdigest())
print(str(uuid4()) != str(uuid4()))
