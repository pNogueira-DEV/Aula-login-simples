#Iniciando o alembic
no terminal:
```bash
python -m alembic init migrations
```


# Apagar o valor da linha 89 - mo arquivo alembic.ini
deixe assim:

sqlalchemy.url = 
 

 # edite o arquivo migrations/env.py

from dotenv import load_dotenv
import os
import database
from database import Bas

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata 


# gere o a migrations com autogenerate
```bash
python -m alembic revision --autogenerate -m "Cria a tabela usuario"
```




#Aplicar a migrations

```bash
python -m alembic upgrade head
```























































































bash
python -m alembic init