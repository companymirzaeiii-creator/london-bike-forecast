from pathlib import Path
from hashlib import sha256
from urllib.request import urlopen
from zipfile import ZipFile

SOURCE = "hmavrodiev/london-bike-sharing-dataset"
DIGEST = "44ecf9ad2768a912f523b939f6d46ca6508984c3f4f09ccad076f177c8c779e3"


def dataset():
    path = Path(__file__).with_name("data.zip")
    if not path.exists():
        with urlopen("https://api.kaggle.com/v1/datasets/download/" + SOURCE, timeout=90) as response:
            data = response.read()
        if sha256(data).hexdigest() != DIGEST:
            raise ValueError("Kaggle archive changed. Check the dataset version.")
        path.write_bytes(data)
    if sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Unexpected local archive")
    return ZipFile(path)
