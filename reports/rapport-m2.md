
# Rapport comparatif — Kubeflow Pipelines vs Airflow (Lab 2)

**Binôme :** Imen Sioua · **Date :** 2026-11-29  
**Machine :** Windows 11, WSL2 Ubuntu 24.04, 16 Go RAM  
**Dataset :** German Credit (1000 lignes)

## 1. Contexte

Nous avons implémenté un pipeline de scoring de crédit avec Kubeflow Pipelines (KFP) et Apache Airflow. Il comprend six étapes : ingestion, validation, préparation, entraînement, évaluation et enregistrement du modèle. Chaque étape s'exécute dans un pod du cluster kind. Les deux implémentations utilisent l'image `scoring-pipeline:1.0.0` et MLflow pour suivre les expériences et enregistrer les résultats. Le modèle obtenu présente un ROC-AUC de 0,8094 et un seuil de 0,3182.

## 2. Résultats quantitatifs

| Mesure | KFP | Airflow |
|---|---:|---:|
| Installation (min) | ≈ 51 (estimé) | non mesuré |
| Premier run complet (min) | 5,0 | 1,2 |
| Relance identique (min) | 2,2 (cache) | non mesuré |
| Hot-reload | non testé | non testé |
| Code spécifique compté (lignes) | 283 | 71 |
| Mémoire observée (GiB) | ≈ 4,3 | ≈ 2,1 |

Le premier run KFP a inclus des téléchargements d'images à froid, contrairement au run Airflow effectué ensuite avec des images déjà présentes. Les durées ne constituent donc pas une comparaison contrôlée. Les lignes KFP comprennent `components.py` et `scoring_pipeline.py`, tandis que les 71 lignes Airflow correspondent uniquement au DAG `dags/scoring_dag.py` et excluent la logique partagée dans `pipelines/stage.py`. Les nombres ne représentent pas le même périmètre de code. La mémoire a été relevée avec `docker stats` pendant l'exécution des stacks respectives ; elle dépend du périmètre de conteneurs observé et de Docker Desktop.

## 3. Analyse qualitative

### Developer experience

KFP demande davantage de code dans les fichiers comptés, notamment pour définir les composants et assembler le pipeline. Airflow présente un DAG plus compact. Toutefois, la comparaison ne mesure pas toute la logique métier, puisque celle-ci est partagée dans `pipelines/stage.py`. Nous ne pouvons donc pas conclure que l'ensemble de l'implémentation Airflow nécessite exactement quatre fois moins de code.

### Scaling

Nous avons utilisé deux workers kind et exécuté un pipeline par orchestrateur. Nous n'avons pas réalisé de tests de charge ou d'exécutions concurrentes. Cette expérience ne permet pas de comparer la scalabilité des deux outils.

### Debugging

Avec KFP, un run a été associé à l'expérience MLflow `Default` au lieu de `scoring`. Une erreur SeaweedFS a également fait échouer une première commande `make kfp`, qui a réussi à la relance. Avec Airflow, le DAG était absent de l'interface. Le dag-processor indiquait un DAG détecté et zéro erreur ; après actualisation de l'interface, le DAG est apparu.

## 4. Recommandation

Pour ce laboratoire, Airflow semble plus simple à décrire grâce à son DAG compact. Cependant, les temps d'exécution ne permettent pas de déclarer Airflow plus rapide, car le run KFP a subi des téléchargements d'images à froid. Les mesures mémoire sont également indicatives et dépendent du périmètre observé. Nous privilégierions Airflow pour ce workflow simple, mais cette recommandation reste provisoire. Des runs répétés dans des conditions identiques, des tests de charge et une comparaison complète du code pourraient modifier notre choix.

## 5. Limites de la comparaison

Nous avons effectué un run par orchestrateur, sauf la relance KFP avec cache. Le dataset contient seulement 1000 lignes et les tests ont été réalisés sur une seule machine avec deux workers kind. Docker Desktop influence la mémoire disponible. Les 51 minutes d'installation KFP sont une estimation incluant un échec et une relance. L'installation Airflow n'a pas été chronométrée. Le hot-reload et la relance Airflow n'ont pas été testés. Enfin, les différences de conditions d'exécution et de périmètre de code limitent la portée de la comparaison.
