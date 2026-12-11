# Notebooks

| Notebook | Dono | Conteúdo |
| --- | --- | --- |
| `01_preparacao.ipynb` | Felipe (DE) | Carga, tipos, nulos, outliers, categorias de NPS, base em `data/processed/` |
| `02_eda.ipynb` | Fernando (DA) | EDA com foco em negócio, detratores, ponto de ruptura, perfis |
| `03_modelo.ipynb` | Carol (DS) | Target, features, split, baseline, modelo, métricas, uso prático |

No começo de cada notebook:

```python
import sys; sys.path.append("..")
from src.config import RAW_FILE, DATA_PROCESSED, FIGURES, SEED
```
