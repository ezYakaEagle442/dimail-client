# dimail-client

A python client to facilitate the use of [dimail-api](https://gitlab.mim-libre.fr/dimail/dimail-api).

## Setup the development environment

### Create a python environment
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Switch to the python venv
```bash
source .venv/bin/activate
```

### Leave the python env (switch back to the default python interpreter)
```bash
deactivate
```

## Update the "raw" client as managed by clientele

```bash
cd dimail/raw
clientele start-api -u https://api.osprod.dimail1.numerique.gouv.fr/openapi.json -a -r -o .
# clientele start-api -u http://localhost:8000/openapi.json -a -r -o .
sed -i -e 's/ = list\[\(.*\)\]/ = pydantic.RootModel[list[\1]]/g' schemas.py
```

```bash
openapi-python-client generate --url http://localhost:8000/openapi.json --output-path dimail/raw2 --overwrite
```
