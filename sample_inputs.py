import pandas as pd
import random

def generate_csv(row: int, filename='input.csv'):
    importance_labels = {
        1: "(1) Not at all important",
        2: "(2) Not very important",
        3: "(3) Fairly important",
        4: "(4) Very important"
    }

    similarity_labels = {
        1: "(1) Not at all similar",
        2: "(2) Slightly similar",
        3: "(3) Fairly similar",
        4: "(4) Very similar"
    }

    agreement_labels = {
        1: "(1) Strongly disagree",
        2: "(2) Slightly disagree",
        3: "(3) Neither agree nor disagree",
        4: "(4) Slightly agree",
        5: "(5) Strongly agree"
    }

    columns = (
        ["ID"] +
        [f"importance_{i}" for i in range(1, 6)] +
        [f"similarity_{i}" for i in range(1, 6)] +
        [f"agreement_{i}" for i in range(1, 11)]
    )

    data = []

    for i in range(1, row + 1):
        sbj_num = i
        importance = [importance_labels[random.randint(1, 4)] for _ in range(5)]
        similarity = [similarity_labels[random.randint(1, 4)] for _ in range(5)]
        agreement = [agreement_labels[random.randint(1, 5)] for _ in range(10)]

        data.append([sbj_num] + importance + similarity + agreement)

    df = pd.DataFrame(data, columns=columns)
    df.to_csv(filename, sep='\t', index=False, encoding='utf-8')

generate_csv(10)