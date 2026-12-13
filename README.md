# sensor-hold-drift-ledger

## Français

Repérer les longues valeurs figées dans un journal de capteurs.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m sensor_hold_drift_ledger examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Repérer les longues valeurs figées dans un journal de capteurs

### Limites

Analyse de données fournies localement. Les résultats dépendent des hypothèses indiquées.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Find long held values in sensor logs.

Synthetic data; no network access or secret required.

```sh
python -m sensor_hold_drift_ledger examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Find long held values in sensor logs

### Limits

Analysis of supplied local data. Results depend on the stated assumptions.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Detectar valores congelados prolongados en registros de sensores.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m sensor_hold_drift_ledger examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Detectar valores congelados prolongados en registros de sensores

### Límites

Análisis de datos locales proporcionados. Los resultados dependen de las hipótesis indicadas.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm
